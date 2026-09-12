---
name: helldivers2-image-fixer
description: 绝地潜兵2配装系统图片诊断与修复技能。当用户说"图片不对"、"图标错了"、"加载的不是这张图"、"显示的是破碎图片"、"图片模糊"、"显示错误图像"等，或发现武器/战备/护甲/载具显示了错误图片时调用。按标准化诊断流程定位图片分辨率链路中的问题并修复。
---

# Helldivers 2 图片诊断与修复技能

本技能用于系统地诊断和修复《Helldivers 2》配装推荐系统（纯静态 SPA `loadout-visual.html`）中的图片显示问题。覆盖武器渲染图、战备图标、护甲图、载具/外骨骼渲染图等所有图片类型。

## 何时使用

当用户：
- 说"XX 图片不对"、"图标错了"、"显示的不是这张图"
- 说"图片模糊"、"破碎图片"、"显示缩略图而不是高清图"
- 说"加载错误图像"、"这个武器显示的是另一个武器的图"
- 说"背景不对"、"边框颜色错了"
- 发现武器/战备/护甲/载具在详情面板或卡片上显示了错误图片

## 图片架构总览（必须理解）

### 三张图片映射表

`loadout-visual.html` 中存在 **四个核心映射表**，图片解析按优先级依次查询：

| 映射表 | 位置（行号约） | 用途 | 映射格式 |
|--------|--------------|------|---------|
| `weaponImageMap` | ~5700-6213 | 武器/投掷物 → 官方渲染文件名 | `'中文名/英文名': 'Official_File_Name.png'` |
| `stratagemImageMap`（全局） | ~6216 | 战备名 → 图标文件名（**不带扩展名**） | `'中文名/英文名': 'Stratagem_Icon_BaseName'` |
| `SELENESTICA_MANUAL_ALIASES` | ~6617-6812 | 通用别名 → Selenestica 规范化名 | `'Wiki_Name': 'selenesticaname'` |
| `stratagemImageMap`（IIFE内） | ~11698 | TrainerApp 战备训练用的副本 | 同全局版 |

**关键约束**：`stratagemImageMap` 有 **两份**（全局 + TrainerApp IIFE 内），修改时 **必须同时更新两份**！

### 图片解析优先级链路（buildImgPaths 函数 ~行6985）

当某战备/武器/护甲需要显示图片时，`buildImgPaths(baseName, subDir)` 按以下优先级生成候选路径（高→低）：

```
优先级  路径类型                   说明
─────  ──────────────────────────  ────────────────────────────────────
  1    official_exact              images/equipment/{完整文件名}（官方Wiki渲染图最高优先）
  2    official_equip_under        images/equipment/{下划线版本}
  3    sel_equip_webp              images/equipment/{Selenestica规范化名}.webp  ← 最容易踩坑！
  4    sel_equip_png               images/equipment/{Selenestica规范化名}.png
  5    info_webp                   images/{subDir}/{baseName}_Info.webp（Wiki卡面）
  6    webp                        images/{subDir}/{baseName}.webp
  7    png                         images/{subDir}/{baseName}.png
  8    jpg                         images/{subDir}/{baseName}.jpg
  9    svg                         images/{subDir}/{baseName}.svg（最后兜底）
 10    xdir_svg                    images/equipment/{baseName}.svg（跨目录兜底）
```

**诊断红线**：优先级 #3 的 `sel_equip_webp` 会抢先匹配 `.webp` 文件！如果存在一个旧的/错误的缩略图（如 `fastreconvehicle.webp` 814字节/126×126），它会覆盖掉正确的高分辨率图。

### Selenestica 规范化规则（toSelenesticaName ~行6955）

```
输入: "M-102 Gunner FRV"
  → 查 SELENESTICA_MANUAL_ALIASES["M-102 Gunner FRV"]（精确匹配）
  → 查 SELENESTICA_MANUAL_ALIASES["M-102_Gunner_FRV"]（空格换下划线）
  → 查 SELENESTICA_MANUAL_ALIASES["M-102 Gunner FRV"]（下划线换空格）
  → 若以上全 miss：
    ① 去掉 "_Info" 后缀
    ② 去掉所有非字母数字
    ③ 转小写
  → 最终: "m102gunnerfrv"
```

**陷阱**：如果 JSON 中 `nameEn` 从 `"M-102 Fast Recon Vehicle"` 变成了 `"M-102 Gunner FRV"`（wiki 更新），但 alias 表没有同步，规范化后变成 `"m102gunnerfrv"` → 找不到对应文件 → 显示破碎图！

### 战备图标专用路径

`getStratagemImagePath(name)`（~行7164）处理战备卡片图标：
1. 查 `stratagemNameToImage[name]`（由 stratagemImageMap 构建）
2. 若以 `_Stratagem_Icon_Background` 结尾：直接拼接 `.svg`（最高优先）
3. 否则走 `buildImgPaths(imgName, 'stratagems')`

### EQUIPMENT_CODE_TO_INFOFILE 兜底映射（~行6816）

按型号前缀匹配：`"M-102"` → `"M-102_Fast_Recon_Vehicle_Info.webp"`。当主映射表 miss 时，这是最后一根救命稻草。

## 标准诊断流程（6步）

### 第0步：先备份！（HARD CONSTRAINT）

**每次修改前必须先备份！** 备份命令：
```powershell
$ts = Get-Date -Format "yyyyMMdd-HHmmss"
$backupDir = "d:\Trae work\超级地球真理部\backup_$ts"
$dirs = @('zh-stats', 'stats', 'images', 'scripts')
$files = @('loadout-visual.html', 'serve.py', 'version.json', '启动配装系统.bat', '启动配装系统.ps1')
New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
foreach ($d in $dirs) { Copy-Item -Path "d:\Trae work\超级地球真理部\$d" -Destination $backupDir -Recurse -Force }
foreach ($f in $files) { Copy-Item -Path "d:\Trae work\超级地球真理部\$f" -Destination $backupDir -Force }
$size = [math]::Round((Get-ChildItem $backupDir -Recurse -File | Measure-Object -Property Length -Sum).Sum/1MB, 2)
$count = (Get-ChildItem $backupDir -Recurse -File).Count
Write-Host "Backup: $backupDir ($count files, $size MB)"
```

### 第1步：定位出问题的条目

从用户描述中提取：
- 条目类型（武器 / 战备 / 护甲 / 载具 / 外骨骼）
- 条目名称（中文 + 英文）
- 错误表现（显示了什么？正确的应该是什么？）

如果用户没提供英文名，从 JSON 中查找：
```python
import json, re
with open('zh-stats/stratagem-战备.json', encoding='utf-8-sig') as f:
    data = json.load(f)
# 遍历所有层级找 name 包含关键词的
def find_key(obj, kw, path=''):
    if isinstance(obj, dict):
        for k,v in obj.items():
            find_key(v, kw, f'{path}.{k}')
    elif isinstance(obj, list):
        for i,v in enumerate(obj):
            find_key(v, kw, f'{path}[{i}]')
    elif isinstance(obj, str) and kw in obj:
        print(f'{path} = {obj}')
find_key(data, '快速侦察')
```

### 第2步：检查 JSON 中的名称

```python
import json
# 查战备 JSON
with open('zh-stats/stratagem-战备.json', encoding='utf-8-sig') as f:
    data = json.load(f)
# 遍历所有 vehicles 分类
def find_all(obj, key=''):
    if isinstance(obj, dict):
        if 'name' in obj and 'nameEn' in obj:
            print(f"  name={obj.get('name')!r}  nameEn={obj.get('nameEn')!r}")
        for k,v in obj.items():
            find_all(v, k)
    elif isinstance(obj, list):
        for v in obj: find_all(v, key)
find_all(data)
```

**关键检查点**：
- `name` 和 `nameEn` 是否与 HTML 中的映射 key 一致？
- 是否有 wiki 更新导致 `nameEn` 变了但 alias 表没同步？

### 第3步：审计所有映射表

用 Grep 搜索所有相关条目：
```bash
# 搜索所有含 "快速侦察" 或 "FRV" 的行
Grep pattern="快速侦察|FRV|Gunner.*FRV|Fast.*Recon" output_mode="content" -n=true

# 搜索 SELENESTICA_MANUAL_ALIASES 中的相关映射
Grep pattern="selenestica.*alias|SELENESTICA_MANUAL"

# 搜索 stratagemImageMap
Grep pattern="stratagemImageMap\s*=\s*\{|const stratagemNameToImage"
```

**必须检查的 4 个位置**：
1. `weaponImageMap`（全局，~行5700）
2. `stratagemImageMap` 全局版（~行6216）
3. `SELENESTICA_MANUAL_ALIASES`（~行6617）—— **最容易丢 key 的地方**
4. `stratagemImageMap` TrainerApp 版（~行11698）—— **常被遗忘的副本**

### 第4步：验证本地图片文件

```python
import os
from PIL import Image

eq_dir = r'd:\Trae work\超级地球真理部\images\equipment'
keyword = 'fastrecon'  # 小写规范化名

for f in sorted(os.listdir(eq_dir)):
    if keyword in f.lower() or 'recon' in f.lower() or 'frv' in f.lower():
        path = os.path.join(eq_dir, f)
        size = os.path.getsize(path)
        try:
            img = Image.open(path)
            print(f"  {f}: {size:,}B, {img.size}, {img.mode}")
        except:
            print(f"  {f}: {size:,}B, CANNOT OPEN!")
```

**发现损坏图片的典型征兆**：
- 小文件（< 2KB）且分辨率极低（< 200×200）：这是缩略图/错误缓存覆盖
- 文件头 RIFF/WEBP 但扩展名不匹配：wiki 可能强制返回 WEBP

### 第5步：修复

#### 场景 A：错误缩略图覆盖了正确图

**症状**：`selenesticaname.webp` 存在但只有几百字节，是被错误下载的缩略图。

**修复**：
```powershell
# 步骤 1: 找到正确的源图片（可能是同目录的 *_Info.webp 或 *_Render.png）
Copy-Item "images\equipment\M-102_Fast_Recon_Vehicle_Info.webp" "images\equipment\fastreconvehicle.webp" -Force

# 步骤 2: 验证替换成功
Get-Item "images\equipment\fastreconvehicle.webp" | Select-Object Length
python -c "from PIL import Image; img = Image.open('images/equipment/fastreconvehicle.webp'); print(img.size)"
```

#### 场景 B：alias 表缺少新 nameEn

**症状**：JSON 中 `nameEn` 改了（如 `"M-102 Gunner FRV"`），但 alias 表只有旧名。

**修复**：在 `SELENESTICA_MANUAL_ALIASES` 中添加新旧两个版本：
```javascript
// 位置：loadout-visual.html ~行6672（现有条目附近）
'M-102_Fast_Recon_Vehicle': 'fastreconvehicle',    // 旧名保留
'M-102 Fast Recon Vehicle': 'fastreconvehicle',    // 旧名保留
'M-102 Gunner FRV': 'fastreconvehicle',            // ← 新增！wiki 新名
'M-102_Gunner_FRV': 'fastreconvehicle',            // ← 新增！下划线变体
```

**修复后必须验证**：
```python
# 模拟 toSelenesticaName 规范化
import re
test_names = ["M-102 Gunner FRV", "M-102_Gunner_FRV"]
for n in test_names:
    s = re.sub(r'_Info$', '', n, flags=re.IGNORECASE)
    s = re.sub(r'[^A-Za-z0-9]', '', s).lower()
    print(f"  '{n}' -> '{s}'")
```

#### 场景 C：alias 表错误映射

**症状**：M-103 Supply FRV 被映射到 `fastreconvehicle`（导致补给FRV显示侦察车图片）。

**修复**：删掉错误映射，让其 fallthrough 到 stratagem SVG（如果有）或添加正确映射：
```javascript
// 删除这两行！M-103/M-104 有自己的 stratagem SVG，不需要 Selenestica 映射
// 'M-103 Supply FRV': 'fastreconvehicle',     ← 删掉
// 'M-103_Supply_FRV': 'fastreconvehicle',     ← 删掉
```

#### 场景 D：stratagemImageMap 缺 key

**症状**：战备卡片显示 emoji 占位符 🚀 而不是正确图标。

**修复**：在 **两份** `stratagemImageMap` 中同时添加中文名 + 英文名：
```javascript
// 全局版 (~行6377)
'M-102 快速侦察载具': 'Fast_Recon_Vehicle_Stratagem_Icon_Background',
'M-102 Fast Recon Vehicle': 'Fast_Recon_Vehicle_Stratagem_Icon_Background',

// TrainerApp IIFE 版 (~行11859) — 必须同步！
'M-102 快速侦察载具': 'Fast_Recon_Vehicle_Stratagem_Icon_Background',
'M-102 Fast Recon Vehicle': 'Fast_Recon_Vehicle_Stratagem_Icon_Background',
```

#### 场景 E：图片格式/下载错误

**症状**：wiki 返回 WEBP 但存成了 .png，或文件头校验失败。

**修复**：检测文件头（前 4 字节）判断真实格式，重命名：
```python
import os
path = r'images\equipment\G-40-K_Melta_Mine_Throwable_Render.png'
with open(path, 'rb') as f:
    header = f.read(4)
    if header[:4] == b'RIFF':  # WEBP
        os.rename(path, path.rsplit('.', 1)[0] + '.webp')
```

### 第6步：验证（必须执行）

#### 本地验证
```python
# JS 语法检查（防丢闭合 } 老 bug）
node -e "
const fs = require('fs');
const html = fs.readFileSync('loadout-visual.html', 'utf8');
const scripts = html.match(/<script[^>]*>([\s\S]*?)<\/script>/g) || [];
for (const m of scripts) {
    const code = m.replace(/^<script[^>]*>/, '').replace(/<\/script>$/, '');
    try { new Function(code); } catch(e) { console.log('ERROR:', e.message.substring(0,80)); }
}
console.log('JS syntax OK');
"

# 服务器验证
python -m http.server 8080 --directory .
# 另开 PowerShell:
Invoke-WebRequest -Uri "http://localhost:8080/images/equipment/fastreconvehicle.webp" -UseBasicParsing | Select-Object Content.Length
```

#### 浏览器验证
- 访问 `http://localhost:8080/loadout-visual.html?v=<新 DATA_VERSION>`
- **Ctrl+Shift+R 硬刷新**（清 7 天图片缓存）
- 找到目标条目，检查图片是否正确
- 打开 DevTools → Network 查看实际加载的图片 URL
- 打开 DevTools → Console 检查 JS 错误

#### 浏览器缓存清除
如果改了 HTML 中的映射，必须同时：
1. 改 `DATA_VERSION`（loadout-visual.html 约行4078）`'v4.0'` → `'v4.1'`
2. 用户执行 Ctrl+Shift+R 硬刷新

## 常见图片名解析结果速查

| JSON nameEn | 规范化结果 | selenestica 文件名 |
|------------|----------|-------------------|
| M-102 Gunner FRV | m102gunnerfrv | 需要 alias: `fastreconvehicle` |
| M-102 Fast Recon Vehicle | m102fastreconvehicle | 需要 alias: `fastreconvehicle` |
| EXO-45 Patriot Exosuit | exo45patriotexosuit | `exo45patriotexosuit.webp` ✅ |
| TD-220 Bastion MK XVI | td220bastionmkxvi | `td220bastionmk16.webp` ✅ |
| MG-206 Heavy Machine Gun | mg206heavymachinegun | `mg206heavymachinegun.webp` |
| B/FLAM-80 Cremator | bflam80cremator | 需要 alias |
| 40-K Meltagun | 40kmeltagun | 需要 alias |

## 下载图片的 wiki URL 模式

```powershell
# 战备图标（SVG）
$url = "https://helldivers.wiki.gg/images/<File_Name>.svg"

# 官方 Special:FilePath 重定向
$url = "https://helldivers.wiki.gg/wiki/Special:FilePath/<FileName>.<ext>"

# 下载命令示例
Invoke-WebRequest -Uri $url -OutFile "path/to/file.webp" -UseBasicParsing

# 检测实际格式（wiki 可能强制返回 WEBP）
$bytes = [System.IO.File]::ReadAllBytes($path)
$magic = [System.Text.Encoding]::ASCII.GetString($bytes[0..3])
if ($magic -eq "RIFF") { # 实际是 WEBP
    Rename-Item $path ($path -replace '\.png$', '.webp')
}
```

## 错误处理清单（失败时检查）

1. **丢闭合 `}` 老 bug**：每次 Edit mapping 表后，必须用 `node -e` 语法检查
2. **两份 stratagemImageMap 必须同步**：全局版 + TrainerApp IIFE 版
3. **图片找不到**：先查 `sel_equip_webp` 优先级路径是否存在坏文件
4. **JSON nameEn 更新了**：alias 表同步更新新旧两个名字
5. **浏览器硬缓存**：必须 bump DATA_VERSION + Ctrl+Shift+R
6. **Wiki 图片 URL 404**：换用 Special:FilePath 模式，或检查文件名大小写/下划线
7. **跨平台路径**：始终用正斜杠 `/`，Windows/PowerShell 路径用双反斜杠 `\\`

## 完成检查清单

每次图片修复完成后，逐项确认：
- [ ] 已创建带时间戳备份
- [ ] JSON 中 name/nameEn 已核对
- [ ] 4 个映射表（weaponImageMap / stratagemImageMap ×2 / SELENESTICA_MANUAL_ALIASES）已更新
- [ ] 损坏图片已替换或删除
- [ ] 新增 alias 键已模拟验证规范化结果
- [ ] JS 语法检查通过（node -e new Function）
- [ ] DATA_VERSION 已 bump
- [ ] HTTP 服务器验证图片 URL 可访问
- [ ] 浏览器硬刷新显示正确
- [ ] DevTools Console 无错误，Network 无 404