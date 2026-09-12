---
name: "helldivers2-ops-guide"
description: "Helldivers 2 配装系统操作指南。当需要启动/验证服务器、读写 JSON、清理临时文件、跨平台安装 Skill、调度子 Skill（数据更新/图片修复）时激活。提供标准化操作流程和 Python 校验脚本。"
---

# Helldivers 2 配装系统 · 操作指南

本 Skill 包含**操作流程 / 工作指南 / 子 Skill 调度规则**。纯功能性操作手册，不含人设和项目架构知识。

## 启动与验证

```bash
# 方式一：双击 启动配装系统.bat（Windows）

# 方式二：命令行
py -3 serve.py
# 打开 http://localhost:8080/loadout-visual.html
# HTTP 200 = 正常
```

冒烟测试清单：
- `http://localhost:8080/loadout-visual.html` → HTTP 200 ✅
- `http://localhost:8080/zh-stats/weapon-武器.json` → HTTP 200 ✅
- F12 Network 面板过滤 `img` → 无 404 ✅

## Python 校验脚本

```python
# 1. 校验所有 JSON 语法 + BOM
import json, os
for f in os.listdir('zh-stats'):
    if f.endswith('.json'):
        with open(f'zh-stats/{f}', 'r', encoding='utf-8-sig') as fp:
            json.load(fp)
        print(f'OK: {f}')

# 2. 检查图片实际分辨率（避免 814B 缩略图）
from PIL import Image
img = Image.open('images/equipment/fastreconvehicle.webp')
print(f'Size: {img.size}')  # 应 >= 600x600

# 3. 检查启动脚本 UTF-8 BOM
import pathlib
bom = pathlib.Path('启动配装系统.bat').read_bytes()[:3]
assert bom == b'\xef\xbb\xbf', '缺少 BOM!'
```

## Node JS 语法检查

```bash
node -e "
const fs = require('fs');
const html = fs.readFileSync('loadout-visual.html', 'utf-8');
// 提取 <script> 标签内容...
new Function(jsCode);
console.log('JS syntax OK');
"
```

## 清理非必要文件（标准清单）

| 类型 | 清理目标 |
|------|---------|
| 临时脚本 | `_*.py`、`fix_plan.txt`、`scan_result.txt` |
| 旧备份 | 只保留最新一个 `backup_*/` |
| 打包产物 | `_release_package/`、`.zip` |
| IDE 镜像 | `.agents/`、`.claude/`、`.qoder/`、`.trae-memory/` |
| Trae 临时 | `skills-lock.json` |
| **保留** | `.git/`、核心应用文件、`.trae/skills/helldivers2-*` |

## 跨平台 Skill 安装路径

本项目 Skill 兼容所有主流 AI IDE，核心是 **Markdown + YAML frontmatter** 格式：

| 平台 | 路径 |
|------|------|
| **Trae** | `.trae/skills/<skill-name>/SKILL.md` |
| **Claude Code** | `.claude/skills/<skill-name>/SKILL.md` |
| **Cursor** | `.cursor/rules/<skill-name>.md` 或粘贴到 Rules 面板 |
| **Windsurf** | `.windsurf/rules/<skill-name>.md` |
| **通用** | 将 SKILL.md 内容粘贴到任何 AI 的 Custom Instructions |

## 子 Skill 调度规则

本项目有 2 个功能型子 Skill，遇到以下场景时自动激活：

| 子 Skill | 触发场景 | 关键词 |
|---------|---------|--------|
| `helldivers2-data-updater` | 游戏数据更新 | "更新游戏数据"、"同步 wiki"、"一句话更新"、"添加新武器/战备" |
| `helldivers2-image-fixer` | 图片问题修复 | "图片不对"、"图标错了"、"破碎图片"、"图片模糊"、"显示错误图像" |

如果子 Skill 不可用（用户环境未安装），则直接执行 `helldivers2-project-guide` 中的架构知识 + 本指南的操作流程。

## 添加新武器/战备 Checklist（18 项）

### 数据层
- [ ] `zh-stats/weapon-武器.json` / `stratagem-战备.json` 追加新条目
- [ ] 字段完整：name, nameZh, nameEn, description, wikiUrl
- [ ] 编码确认：UTF-8 BOM（Python `utf-8-sig` 可读取）

### 图片层
- [ ] 下载官方图片到 `images/equipment/`
- [ ] PIL 检查分辨率 ≥ 400×400
- [ ] 删除可能存在的低质量缩略图（sel_equip_webp）

### HTML 同步层（4 张映射表）
- [ ] `weaponImageMap`：中文名 key + 英文名 key
- [ ] `stratagemImageMap`（全局）：不带扩展名的基名
- [ ] `SELENESTICA_MANUAL_ALIASES`：空格版 + 下划线版两个 key
- [ ] `stratagemImageMap`（IIFE 副本）：必须与全局版一致

### 验证层
- [ ] Python JSON 语法校验（11 个文件全部通过）
- [ ] Node JS 语法校验
- [ ] `version.json` DATA_VERSION bump
- [ ] 浏览器 Ctrl+Shift+R 硬刷新
- [ ] F12 Network 无 404 图片请求

## 交叉引用

- 如需**人设 / 语气 / 沟通风格** → 参考 `general-blasc-persona`
- 如需**项目技术知识 / 架构参考 / 行号锚点** → 参考 `helldivers2-project-guide`
