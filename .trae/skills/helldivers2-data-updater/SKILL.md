---
name: helldivers2-data-updater
description: 绝地潜兵2配装系统数据更新技能。当用户提到"更新游戏数据"、"同步wiki"、"添加新武器/战备/护甲/载具"、"游戏更新了"、"一句话更新"时调用。完整覆盖：wiki抓取 → JSON写入+翻译+UTF-8 BOM → 图片下载+格式/缩略图验证+4张HTML映射表同步 → JS语法检查+DATA_VERSION bump → 浏览器验证。
---

# 绝地潜兵2 数据更新技能

本技能用于在《Helldivers 2》游戏内容更新后，按项目现有数据标准将新信息加入到配装推荐系统中。支持通过一句话指令触发完整的更新流程。

## 何时使用

当用户：
- 说"更新游戏数据"、"同步wiki"、"检查更新"
- 说"添加新武器/战备/任务/护甲/敌人/强化"
- 说"游戏更新了，帮我同步"
- 提供一句简短更新指令（如"添加新武器 AR-100"）
- 要求按现有标准扩展任意类别数据

## 项目数据标准（必须严格遵守）

### 文件分布

| 类别 | 英文数据(权威源) | 中文数据 | 详情补充 |
|------|-----------------|---------|---------|
| 武器 | `stats/weapon-武器.json` | `zh-stats/weapon-武器.json` | `zh-stats/wiki-details.json` |
| 战备 | `stats/stratagem-战备.json` | `zh-stats/stratagem-战备.json` | `zh-stats/wiki-details.json` |
| 任务 | `stats/mission-任务.json` | `zh-stats/mission-任务.json` | （同文件内 wikiContent 字段） |
| 护甲 | `stats/armor-护甲.json` | `zh-stats/armor-护甲.json` | `zh-stats/wiki-details.json` |
| 强化 | `stats/booster-强化.json` | `zh-stats/booster-强化.json` | `zh-stats/wiki-details.json` |
| 敌人 | `stats/enemy-敌人.json` | `zh-stats/enemy-敌人.json` | - |
| 机制 | `stats/mechanics-机制.json` | `zh-stats/mechanics-机制.json` + `zh-stats/mechanics-deep-深度机制.json` | - |
| 星球 | `stats/planet-星球.json` | `zh-stats/planet-星球.json` | - |

### 数据结构标准

#### 武器（weapon-武器.json）
顶层分类键：`primary`/`secondary`/`throwable`/`support`。
子分类键如：`assaultRifle`/`shotgun`/`smg`/`marksmanRifle`/`energy`/`explosive` 等。
每件武器必备字段：
```json
{
  "name": "AR-23 Liberator",
  "nameZh": "AR-23 解放者",
  "armorPenetration": "Light|Medium|Heavy|Anti-Tank I-VI|Unarmored I-II|空字符串",
  "fireRate": "640",
  "recoil": "10.5",
  "horizontalRecoil": "6",
  "verticalRecoil": "15",
  "spread": "↔[2.00] ↕[2.00]",
  "sway": "1",
  "ergonomics": "65",
  "magazineSize": "45",
  "reserveMagazines": "8",
  "startingMags": "6",
  "magsFromSupply": "8",
  "magsFromAmmoBox": "4",
  "projectileMass": "4.5 g",
  "projectileVelocity": "900 m/s",
  "dragFactor": "30%",
  "gravityFactor": "100%",
  "penetrationSlowdown": "25%",
  "damage": "90",
  "armorDamage": "22",
  "directPenetration": "Light",
  "slightAnglePenetration": "Light",
  "largeAnglePenetration": "Light",
  "extremeAnglePenetration": "Unarmored I",
  "demolitionsForce": "10",
  "staggerForce": "15",
  "pushForce": "10"
}
```
**穿甲等级取值（与游戏内AP系统对应）**：
- `Unarmored I` → AP0
- `Unarmored II` → AP1
- `Light` → AP2
- `Medium` → AP3
- `Heavy` → AP4
- `Anti-Tank I` → AP5
- `Anti-Tank II` → AP6
- `Anti-Tank III` → AP7
- `Anti-Tank IV` → AP8
- `Anti-Tank V` → AP9
- `Anti-Tank VI` → AP10
- `No Hitbox` → 无碰撞
- 空字符串 → 无穿甲
- 战备/弹丸字段可能含 `AP5 Anti-Tank I` 前缀格式

#### 战备（stratagem-战备.json）
顶层分类键：`offensive`/`defensive`/`supply`/`mission`/`emplacement`/`vehicle`/`backpack`。
子分类键如：`orbital`/`eagle`/`sentry`/`minefield`/`weapon`/`support` 等。
每个战备必备字段：
```json
{
  "name": "Orbital Precision Strike",
  "nameZh": "轨道精准攻击",
  "cooldown": "90s",
  "cost": "免费",
  "unlockLevel": 1,
  "stratagemCode": "右-右-上",
  "source": "Bridge",
  "callInTime": "4.45 seconds",
  "upgradedCallInTime": "3.45 seconds",
  "uses": "Unlimited",
  "cooldownWithMorale": "85.5 seconds",
  "damage": "4000",
  "armorDamage": "4000",
  "penetration": "Anti-Tank IV",
  "description": "英文描述",
  "projectile": { "type": "...", "mass": "...", "muzzleVelocity": "...", "drag": "...", "gravity": "...", "directDamage": "...", "penetration": "AP8 Anti-Tank IV (...)", "demolition": "...", "stagger": "...", "push": "..." },
  "explosion": { "type": "...", "innerRadius": "...", "outerRadius": "...", "shockwaveRadius": "...", "innerDamage": "...", "outerDamage": "...", "penetration": "AP6 Anti-Tank II", "demolition": "...", "stagger": "...", "push": "..." },
  "targetingAlgorithm": { "targeting": "...", "note": "...", "lineOfSight": "..." },
  "hiddenMechanics": ["..."],
  "shipModuleEffects": ["..."]
}
```
**战备代码方向**：`上`/`下`/`左`/`右`（中文）或 `↑`/`↓`/`←`/`→`（符号）。
**战线专属战备代码**（仅 SSSD Delivery 等）：
- 机器人战线：`↓↓↓↓↓↑↑`
- 终结族/光能族战线：`↓↓↓↑↑`
- 其他战备在所有战线通用

#### 任务（mission-任务.json）
顶层分类键：`main`/`terminids`/`automatons`/`illuminate`/`tactical`。
每个任务项必备字段：
```json
{
  "name": "Activate Fuel Pumps",
  "nameZh": "启动燃料泵",
  "description": "英文简述",
  "descriptionZh": "中文详细步骤",
  "difficulty": "Trivial to Easy",
  "difficultyZh": "简单至普通",
  "duration": "短|中等|长",
  "objectiveType": "目标点|数据上传|破坏|占领|...",
  "enemies": "所有|终结族|机器人|光能族",
  "recommendedLoadout": "防御型|平衡型|爆破型|...",
  "rewards": "500补给币，100经验",
  "wikiUrl": "https://helldivers.wiki.gg/wiki/...",
  "wikiContent": "中文wiki摘要",
  "minLevel": 1,
  "maxLevel": 2,
  "faction": "all|terminids|automatons|illuminate",
  "missionType": "main|tactical",
  "tags": ["commando"],
  "requiresMainTag": "commando"
}
```
**难度范围**（minLevel/maxLevel 必须满足 min ≤ max）：
- Trivial=1, Easy=2, Medium=3, Hard=4, Challenging=5, Helldive=6, Super Helldive=7-10
**双角色任务**：自动检测（同时出现在 main 和 tactical 中的任务），无需手动标记。
**标签机制**：主任务用 `tags` 标记类型，战术目标用 `requiresMainTag` 声明依赖。

#### 护甲（armor-护甲.json）
顶层分类键：`light`/`medium`/`heavy`。
```json
{
  "name": "SC-34 Infiltrator",
  "nameZh": "SC-34 \"深入敌阵\"",
  "armorRating": "70",
  "movementSpeed": "530",
  "staminaRegen": "115",
  "effect": "",
  "passiveAbility": "Scout",
  "passiveAbilityZh": "侦察",
  "passiveDescription": "英文被动描述",
  "passiveDescriptionZh": "中文被动描述",
  "description": "中文背景描述",
  "warbond": "Warbond Page 1"
}
```

#### 强化（booster-强化.json）
```json
{
  "name": "Hellpod Space Optimization",
  "nameZh": "绝地喷射舱空间优化",
  "description": "英文描述",
  "descriptionZh": "中文描述",
  "warbond": "Helldivers Mobilize",
  "warbondZh": "地狱潜兵动员",
  "price": "15 Medals",
  "priceZh": "15 勋章",
  "wikiUrl": "https://helldivers.wiki.gg/wiki/...",
  "procurement": { "warbondPage": 3, "medals": 15 },
  "effectValue": "...",
  "detailedDescription": "...",
  "tacticalInfo": ["..."],
  "interactions": ["..."],
  "changeHistory": [{ "patch": "...", "description": "..." }],
  "statistics": {},
  "knownIssues": []
}
```

### wiki-details.json 结构
武器/战备/护甲/强化详情补充：
```json
{
  "weapons": [
    {
      "nameZh": "AR-23 解放者",
      "nameEn": "AR-23 Liberator",
      "slot": "primary|secondary|throwable|support",
      "category": "assaultRifle",
      "armoryDescription": "中文军械库描述",
      "armorySource": "Armory description",
      "tacticalInfo": [{ "text": "...", "sub": ["..."] }],
      "procurement": "获取途径",
      "firingModes": "Auto、Semi、Burst",
      "weaponTraits": "Light Armor Penetrating",
      "scopeOptions": "25m、50m、100m",
      "source": "Starter Equipment",
      "dps": "960"
    }
  ],
  "stratagems": [...],
  "armor": [...],
  "boosters": [...]
}
```

### 文件编码规范（HARD CONSTRAINTS）
- 所有 JSON 文件含 UTF-8 BOM（Python 读取用 `encoding='utf-8-sig'`）
- 启动脚本（`启动配装系统.bat`/`启动配装系统.ps1`）必须：
  - 包含 UTF-8 BOM
  - 使用 CRLF 行尾符
  - 设置 `PYTHONUTF8=1` 和 `PYTHONIOENCODING=utf-8` 环境变量
  - PowerShell 脚本需设置 `[Console]::OutputEncoding = UTF8`

## 图片资源规范

### 战备/武器/装备图片
- 路径：`images/stratagems/`（战备图标）或 `images/equipment/`（武器/护甲信息图）
- 标准战备图标背景：`#011419`（深色背景），边框 `#55b9d2`（蓝色）
- 文件命名规则：
  - 战备：`<NameEn_With_Underscores>_Stratagem_Icon_Background.svg`（如 `Orbital_Precision_Strike_Stratagem_Icon_Background.svg`）
  - 装备信息图：`<型号>_Info.webp`（如 `AR-23_Liberator_Info.webp`）或 `<型号>_Primary_Render.png`
  - Selenestica 规范化图：全小写无分隔符 + `.webp`（如 `fastreconvehicle.webp`、`exo45patriotexosuit.webp`）
- 漫游车等特殊战备需要标准蓝色边框（参考 `LAS-5_Rover_Stratagem_Icon_Background.svg`）
- 缺失图标时显示 `⚡` 错误占位符

### 图片下载来源
- 战备图标（官方 SVG）：`https://helldivers.wiki.gg/wiki/Special:FilePath/<NameEn>_Stratagem_Icon_Background.svg`
- 武器/护甲/载具信息图：从 wiki 页面抓取 Special:FilePath 重定向
- **格式检测 HARD CONSTRAINT**：wiki 可能返回 WEBP 但存成 .png（或反之），下载后必须检查文件头：
  ```python
  with open(filepath, 'rb') as f:
      header = f.read(4)
  if header[:4] == b'RIFF':  # 实际是 WEBP 格式
      os.rename(filepath, filepath.rsplit('.', 1)[0] + '.webp')
  ```
- **缩略图覆盖检测 HARD CONSTRAINT**：用 PIL 检查分辨率，若 < 300×300 且文件 < 5KB，说明是被错误下载的缩略图/低质量缓存，必须重下

### 必须同步的 4 张 HTML 映射表（HARD CONSTRAINT）

每次更新条目涉及图片时，以下 **4 张映射表必须全部检查并同步**：

| 映射表 | `loadout-visual.html` 位置 | 用途 | 同步约束 |
|--------|--------------------------|------|---------|
| `weaponImageMap` | ~行5700-6213 | 武器/投掷物中文名 → 官方渲染文件名 | 中文 key + 英文 key 成对添加 |
| `stratagemImageMap`（全局版） | ~行6216 | 战备名 → 图标文件名（**不带扩展名**） | 中文 key + 英文 key |
| `SELENESTICA_MANUAL_ALIASES` | ~行6617-6812 | 通用名 → Selenestica 规范化名 | 必须添加 `nameEn` 和 `nameEn_with_underscores` 两个变体 |
| `stratagemImageMap`（TrainerApp IIFE 版） | ~行11698 | 战备训练 Tab 用的副本 | **必须与全局版完全同步！** 常被遗忘 |

**额外映射表**：`EQUIPMENT_CODE_TO_INFOFILE`（~行6816）—— 按型号前缀兜底匹配。新增武器/战备含特殊型号前缀时需补入。

**高风险**：如果 JSON `nameEn` 被 wiki 更新（如 `"M-102 Fast Recon Vehicle"` → `"M-102 Gunner FRV"`），必须在 alias 表中同时保留新旧两个 nameEn，否则规范化后找不到文件 → 显示破碎图！

### 图片解析优先级链路（buildImgPaths ~行6985）

图片加载按以下优先级匹配，**高优先级存在坏文件会覆盖正确图**：
```
 1  official_exact           images/equipment/{完整官方文件名}.ext （最高）
 2  official_equip_under     images/equipment/{下划线版本}
 3  sel_equip_webp           images/equipment/{selenestica}.webp    ← 最容易被坏缩略图污染！
 4  sel_equip_png            images/equipment/{selenestica}.png
 5  ...info/webp/png/svg    其他优先级路径
 10 xdir_svg                 images/equipment/{baseName}.svg       （最低兜底）
```

**诊断红线**：优先级 #3 的 `.webp` 会抢先加载！如果目录存在一个 814B/126×126 的 `fastreconvehicle.webp`（旧缩略图/错误缓存），它会 **跳过** 正确的 75KB/600×600 图直接被显示。

### Selenestica 规范化规则（toSelenesticaName ~行6955）

```
输入 nameEn: "M-102 Gunner FRV"
  ① 查 SELENESTICA_MANUAL_ALIASES["M-102 Gunner FRV"]
  ② 查 SELENESTICA_MANUAL_ALIASES["M-102_Gunner_FRV"]
  ③ 查 SELENESTICA_MANUAL_ALIASES["M-102 Gunner FRV"]
  ④ 若以上全 miss：去 _Info 后缀 → 去非字母数字 → 转小写
     最终: "m102gunnerfrv" → 找不到对应文件 → 破碎图！
```

因此每次 nameEn 变更时，必须同步更新 alias 表！

### 战备图标专用路径（getStratagemImagePath ~行7164）
战备卡片图标优先查 `stratagemImageMap`（builds `stratagemNameToImage`），若以 `_Stratagem_Icon_Background` 结尾则直接拼接 `.svg` 最高优先，否则走 `buildImgPaths`。

## 一句话更新工作流

### 触发示例
- "添加新武器 AR-100 新步枪"
- "同步wiki更新"
- "添加新战备 轨道激光炮"
- "添加新任务 破坏燃料库"
- "添加新护甲 CE-67 防爆装甲"

### 标准流程（6 步）

#### 第1步：确认更新范围
从用户一句话中解析：
- 更新类别（武器/战备/任务/护甲/强化/敌人/机制）
- 更新动作（新增/修改/删除/同步）
- 目标条目名称（中英文）
- 若信息不全，用 AskUserQuestion 询问关键信息（wiki URL、英文名、所属类别等）

#### 第2步：抓取权威数据
**数据权威来源**：https://helldivers.wiki.gg/wiki/
- 使用 WebFetch 工具获取对应 wiki 页面
- 解析页面提取：名称、数值、描述、机制、隐藏机制、舰船模块效果等
- 对于数值类字段，必须从wiki表格中精确提取，不可臆造

#### 第3步：写入英文数据（stats/）
- 按上述数据结构标准，将英文数据写入对应的 `stats/*.json`
- 插入位置：找到所属子分类数组，追加到末尾
- 保留 UTF-8 BOM（用 Python `utf-8-sig` 写入，或用 Edit 工具直接编辑保持原编码）
- 必须包含所有必备字段，缺失字段填空字符串 `""` 或合理默认值

#### 第4步：翻译并写入中文数据（zh-stats/）
- 翻译所有字段为中文（`nameZh`/`descriptionZh`/`difficultyZh` 等）
- 严格遵守项目翻译术语标准（参考 `scripts/translations.json`）
- 同步更新 `zh-stats/wiki-details.json`（武器/战备/护甲/强化的详情补充）
- 翻译原则：
  - 武器/战备型号保留英文原名（如 AR-23、LAS-5）
  - 游戏术语遵循官方简中翻译（如 "Liberator" → "解放者"）
  - 描述性文字翻译为流畅中文

#### 第5步：下载图片资源 + 同步 4 张映射表

##### 5a. 下载与格式验证
- **战备图标（SVG）**：从 wiki Special:FilePath 下载 `<NameEn>_Stratagem_Icon_Background.svg` → `images/equipment/`
  ```powershell
  Invoke-WebRequest -Uri "https://helldivers.wiki.gg/wiki/Special:FilePath/<NameEn>_Stratagem_Icon_Background.svg" `
    -OutFile "images/equipment/<NameEn>_Stratagem_Icon_Background.svg" -UseBasicParsing
  ```
- **武器/护甲/载具渲染图**：从 wiki 页面抓取 → `images/equipment/`（优先 Primary/Secondary/Support Render，其次 _Info）
- **格式检测（强制）**：下载后用 Python 检测文件头，wiki 常返回 WEBP 但用户请求 .png
- **缩略图检测（强制）**：用 PIL 验证分辨率 ≥ 300×300 且文件 ≥ 5KB
  ```python
  from PIL import Image
  img = Image.open("images/equipment/xxx.webp")
  assert img.size[0] >= 300 and img.size[1] >= 300, f"THUMBNAIL! {img.size} — redownload required"
  ```
- **确保标准样式**：战备图标背景 `#011419` + 边框 `#55b9d2`
- **图片缺失**：记录到缺失列表，跳过映射表更新

##### 5b. 同步 4 张 HTML 映射表（HARD CONSTRAINT，漏改 = 破碎图）

JSON 写入完成 + 图片下载完成后，**必须**按以下清单同步 HTML 映射表。**每次 nameEn 变更（wiki 改名）时，保留旧名 + 添加新名**（防回归）。

**① `weaponImageMap`**（武器/投掷物，~行5700）
```javascript
'中文名': 'Official_File_Name.png',           // 中文 key
'Official Name': 'Official_File_Name.png',    // 英文 key
```

**② `stratagemImageMap` 全局版**（战备，~行6216）—— **值不带扩展名！**
```javascript
'中文战备名': 'Stratagem_Icon_Base_Name',     // 值不带 _Background.svg
'English Name': 'Stratagem_Icon_Base_Name',
```

**③ `SELENESTICA_MANUAL_ALIASES`**（通用规范化，~行6617）
```javascript
'Official Name': 'selenesticaname',           // 空格版本
'Official_Name': 'selenesticaname',           // 下划线版本（两个都要！）
// 若 nameEn 被 wiki 更新：保留旧名 + 添加新名
'Old Name_En': 'selenesticaname',
'New Name_En': 'selenesticaname',             // ← 新 wiki 名
```

**④ `stratagemImageMap` TrainerApp IIFE 版**（战备训练 Tab，~行11698）—— **必须与全局版完全相同！**

##### 5c. 额外检查
- 新增武器/战备含特殊型号前缀（如 `"M-102 Gunner FRV"` 需规范化为 `"m102gunnerfrv"` 但 alias 命中 `"fastreconvehicle"`）→ 补入 `EQUIPMENT_CODE_TO_INFOFILE`（~行6816）
- `stratagem-trainer.html` 独立图片映射（~行1285-1385），也需同步（若用到新条目）

#### 第6步：校验与同步

##### 6a. JSON 语法校验（必须执行）
```bash
# 对每个修改的 JSON 文件
python -c "import json; json.load(open('zh-stats/weapon-武器.json', encoding='utf-8-sig'))"
```
若报错，用 Python 找具体行号修复；修改保留 UTF-8 BOM（`encoding='utf-8-sig'`）。

##### 6b. JS 语法校验（HARD CONSTRAINT — 防丢闭合 `}` 老 bug）
```bash
# loadout-visual.html
node -e "
const fs = require('fs');
const html = fs.readFileSync('loadout-visual.html', 'utf8');
const scripts = html.match(/<script[^>]*>([\s\S]*?)<\/script>/g) || [];
for (const m of scripts) {
    try { new Function(m.replace(/<\/?script[^>]*>/g, '')); }
    catch(e) { console.log('ERR:', e.message.substring(0, 70)); process.exit(1); }
}
console.log('JS OK');
"
```

##### 6c. DATA_VERSION + version.json 更新
- `loadout-visual.html` ~行4078：`DATA_VERSION = 'v4.0'` → bump to `'v4.1'`（或 +0.0.1）
- `version.json`：`version` +0.0.1，`updateCount` +1，`changelog` 追加本次更新摘要

##### 6d. 图片文件完整性验证（必须）
```python
import os
from PIL import Image
eq = 'images/equipment/'
for f in sorted(os.listdir(eq)):
    if f.endswith(('.webp','.png')):
        size = os.path.getsize(eq + f)
        try:
            img = Image.open(eq + f)
            w, h = img.size
            if w < 300 or h < 300 or size < 5000:
                print(f"⚠️ THUMBNAIL: {f} ({w}x{h}, {size}B) ← BAD!")
            else:
                print(f"  OK: {f} ({w}x{h}, {size//1024}KB)")
        except Exception as e:
            print(f"❌ CORRUPT: {f} → {e}")
```

##### 6e. 服务器 + 浏览器验证
- HTTP 服务器（端口 8080）：验证新图片 URL 可访问
  ```powershell
  try { $r = Invoke-WebRequest "http://localhost:8080/images/equipment/xxx.webp" -UseBasicParsing; Write-Host "$($r.Content.Length)B OK" } catch { Write-Host "FAIL: $_" }
  ```
- 浏览器 **Ctrl+Shift+R 硬刷新**（清 7 天图片缓存）
- 访问 `http://localhost:8080/loadout-visual.html?v=<DATA_VERSION>` 验证新条目显示
- 访问 `http://localhost:8080/stratagem-trainer.html?v=<DATA_VERSION>` 验证战备训练器
- DevTools Console 检查 JS 错误；Network 检查图片 404

##### 6f. 搜索关键词验证（收尾）
```bash
# 确认 4 张映射表都已同步新 nameEn
Grep pattern="<New NameEn>" output_mode=count path=loadout-visual.html
# 应返回 ≥ 2（全局 stratagemImageMap）+ ≥ 1（alias 表）
# TrainerApp IIFE 版还应有 ≥ 1
```

## 特殊更新场景

### 添加战线专属战备
1. 在 `stratagem-战备.json` 中按战线记录不同代码
2. 更新 `stratagem-trainer.html` 的 `FACTION_CODES` 映射
3. 更新 `getEffectiveCode()` 函数逻辑（若需要）
4. 添加战线徽章 `.tag.faction`（紫色调 #b89cff/#8a6bbf）

### 添加双角色任务
- 无需手动标记，系统会自动检测
- 只需在 `main` 和 `tactical` 两个分类中分别添加同名任务
- 难度范围会自动在 UI 中显示为"兼支线"/"兼主线"徽章

### 添加 Commando 任务相关
- 主任务添加 `"tags": ["commando"]`
- 相关战术目标添加 `"requiresMainTag": "commando"`

### 更新现有条目
- 同时修改 `stats/` 和 `zh-stats/` 两个版本
- 检查 `wiki-details.json` 是否需要同步更新
- 检查 HTML 中的硬编码引用（用 Grep 搜索英文名）

## 工作流约定

- **数据修改后必须用 Python 校验 JSON 语法**：
  - PowerShell 内联 Python 含引号/f-string 易出错
  - 改用临时 `.py` 脚本（用完删除）
  - 读取用 `encoding='utf-8-sig'`，写入用 `encoding='utf-8'`（保留 BOM 用 `utf-8-sig`）
- **浏览器验证地址**：http://localhost:8080/loadout-visual.html
- **战备名"增援"**曾从"呼叫增援"重命名（跨 16 文件），描述性文本中的"呼叫增援"未改
- **数据权威来源**：https://helldivers.wiki.gg/wiki/Missions

## 完成清单

每次更新完成后，逐项确认（**图片相关检查项标 🔷**）：
- [ ] `stats/*.json` 已更新（含 UTF-8 BOM）
- [ ] `zh-stats/*.json` 已更新（含 UTF-8 BOM）
- [ ] `zh-stats/wiki-details.json` 已更新（如适用）
- [ ] JSON 语法校验通过
- [ ] JS 语法校验通过（`node -e new Function` 检查，防丢闭合 `}`）
- [ ] 🔷 图片资源已下载到正确目录（`images/equipment/` 或 `images/stratagems/`）
- [ ] 🔷 图片格式验证通过（文件头 RIFF/WEBP → 扩展名正确）
- [ ] 🔷 图片分辨率验证通过（≥ 300×300，无坏缩略图）
- [ ] 🔷 `weaponImageMap` 已同步（中文 key + 英文 key 成对）
- [ ] 🔷 `stratagemImageMap` 全局版 + TrainerApp IIFE 版已同步（**两份必须一致**）
- [ ] 🔷 `SELENESTICA_MANUAL_ALIASES` 已同步（`nameEn` + `nameEn_underscores` 两个变体）
- [ ] 🔷 若 nameEn 被 wiki 更新：旧 alias 保留 + 新 alias 添加
- [ ] `loadout-visual.html` 战线专属代码 `FACTION_CODES` 已更新（如适用）
- [ ] `stratagem-trainer.html` 战备代码/战线映射已更新（如适用）
- [ ] 浏览器 **Ctrl+Shift+R** 硬刷新验证显示正常
- [ ] DevTools Console 无 JS 错误，Network 无图片 404
- [ ] `DATA_VERSION` 已 bump（`loadout-visual.html` ~行4078）
- [ ] `version.json` 的 `version`/`lastUpdate`/`updateCount`/`changelog` 已更新

## 错误处理

- **JSON 语法错误**：用 Python `json.tool` 模块定位行号修复；修改保留 UTF-8 BOM（`encoding='utf-8-sig'`）

### 图片/映射相关错误（5 种典型场景）

1. **场景 A：坏缩略图覆盖正确图**（优先级 #3 `sel_equip_webp` 抢先加载了 126×126 缩略图）
   - 症状：页面显示模糊/破碎图，文件只有 < 2KB 且分辨率 < 200×200
   - 修复：`Copy-Item 正确_75KB_图片.webp 坏缩略图.webp -Force`，或直接 `Remove-Item` 删除坏图让 fallback 生效

2. **场景 B：wiki 改名导致 alias 表缺新 nameEn**
   - 症状：JSON `nameEn = "M-102 Gunner FRV"`，但 alias 只有旧名 `"M-102 Fast Recon Vehicle"` → 规范化为 `"m102gunnerfrv"` → 找不到文件
   - 修复：在 `SELENESTICA_MANUAL_ALIASES` 添加新旧两个 nameEn → 同一个规范化目标

3. **场景 C：alias 表错误映射**（如 M-103 Supply FRV → `fastreconvehicle`）
   - 症状：不同战备显示了同一张错误图片
   - 修复：删掉错误 alias（让其 fallthrough 到 stratagem SVG 或独立规范化）

4. **场景 D：两份 stratagemImageMap 不同步**（常见！）
   - 症状：配装推荐页显示正确图标，但战备训练 Tab 显示破碎图（或反之）
   - 修复：Grep 搜索 `stratagemImageMap` 的所有出现，确认 4 份（2× stratagemImageMap + alias + weaponImageMap）都同步

5. **场景 E：下载格式不匹配**（wiki 返回 WEBP 但存成 .png）
   - 症状：浏览器能显示但文件头和扩展名不一致，或 PIL 读取报错
   - 修复：检测文件头（前 4 字节 `RIFF` → WEBP），用 Python `os.rename` 改扩展名

**其他错误**：
- **JS 丢闭合 `}`**：Edit 工具吞括号老 bug → 每次改完用 `node -e new Function` 语法检查
- **浏览器硬缓存**：改了图片/HTML 但仍显示旧图 → 必须 bump `DATA_VERSION` + Ctrl+Shift+R
- **wiki 图片 URL 404**：换 `Special:FilePath` 模式或检查文件名大小写/下划线
- **跨平台路径**：始终用正斜杠 `/`，Windows/PowerShell 内部路径用双反斜杠 `\\`
- **翻译术语不一致**：参考 `scripts/translations.json` 和现有同类条目
- **战线代码错误**：核对 wiki 任务页面（如 SSSD Delivery 页面底部说明）
- **穿甲等级映射错误**：核对 `zh-stats/mechanics-deep-深度机制.json` 中的 AP 系统定义
