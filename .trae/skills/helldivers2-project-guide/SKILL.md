---
name: "helldivers2-project-guide"
description: "Helldivers 2 配装系统项目技术知识库。当需要查阅项目目录结构、数据编码规则、图片映射表架构、buildImgPaths 优先级链、关键代码行号锚点、已知故障历史时激活。纯参考手册，不含操作指令。"
---

# Helldivers 2 配装系统 · 项目技术知识库

本 Skill 是**纯参考手册**，包含 Helldivers 2 配装系统的完整架构知识。需要修改、调试、扩展项目时查阅。

## 项目概况

- **类型**：纯静态 SPA 单文件应用，无后端、无构建、无 npm 依赖
- **入口**：`loadout-visual.html`（三 Tab：⚓ 配装推荐 / 🎯 战备训练 / 👾 敌人情报）
- **独立备份**：`stratagem-trainer.html`（战备训练独立运行版本）
- **服务器**：`serve.py`（Python 3 http.server，端口 8080，gzip 压缩，图片 7 天缓存）
- **版本**：v4.1.0，数据更新至 2026-09-09

## 目录结构

```
超级地球真理部/
├── loadout-visual.html          主 SPA（560 KB，三 Tab）
├── stratagem-trainer.html       战备训练独立备份
├── serve.py                     Python 3 HTTP 服务器
├── version.json                 版本号 + 更新日志
├── 启动配装系统.bat             Windows 一键启动（UTF-8 BOM + CRLF）
├── 启动配装系统.ps1             PowerShell 启动
├── .gitignore                   Git 排除规则
├── zh-stats/                    ⚠️ 唯一权威数据源（全部 UTF-8 BOM）
│   ├── weapon-武器.json         主副武器 + 投掷物（200+ 条目）
│   ├── stratagem-战备.json      战备数据 + 激活代码（108 项）
│   ├── mission-任务.json        任务 + 双角色自动检测 + tags/requiresMainTag
│   ├── armor-护甲.json          护甲（含 Castellan's Creed TG-8/TG-122）
│   ├── enemy-敌人.json          敌人（三阵营）
│   ├── booster-强化.json        强化/奖章
│   ├── mechanics-机制.json      核心机制
│   ├── mechanics-deep-深度机制.json   ⚠️ B 站配装来源
│   ├── combat-战斗.json         战斗数据
│   ├── planet-星球.json         星球数据
│   └── wiki-details.json       Wiki 补充文本
├── images/
│   ├── equipment/                969 文件 · 武器/护甲/战备渲染图
│   └── stratagems/              582 文件 · 战备专属图标集
└── scripts/translations.json    UI 翻译
```

## 编码规则

- 所有 `zh-stats/*.json` 必须是 **UTF-8 BOM**
- Python 读取用 `encoding='utf-8-sig'`

```python
# 正确读取
with open('zh-stats/weapon-武器.json', 'r', encoding='utf-8-sig') as f:
    data = json.load(f)

# 正确写入（保留 BOM）
import codecs
with codecs.open('zh-stats/weapon-武器.json', 'w', encoding='utf-8-sig') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
```

## 图片架构 · 4 张映射表（必须同步修改）

| 映射表 | 行号约 | 格式 | 说明 |
|--------|--------|------|------|
| `weaponImageMap` | ~5700 | `'中文名/英文名': 'Official_File_Name.png'` | 武器/投掷物 → 文件名 |
| `stratagemImageMap`（全局） | ~6216 | `'战备名': 'Icon_Base_Name'`（**不带扩展名**） | 战备 → 图标基名 |
| `SELENESTICA_MANUAL_ALIASES` | ~6617 | `'Wiki_Name': 'selenesticaname'`（**空格版 + 下划线版**两个 key 都要） | 英文别名 → 规范化名 |
| `stratagemImageMap`（IIFE 副本） | ~11698 | 同全局版 | TrainerApp 内部副本，**必须与全局版一致** |

## buildImgPaths 优先级链（图片查找顺序）

```
Level 1: {base}/weapon_官方名_Info.webp      最高质量官方 Info 图
Level 2: {base}/weapon_官方名.webp            官方标准渲染图
Level 3: {base}/sel_equip_webp/xxx.webp       ⚠️ 缩略图，会抢占所有高级图！
Level 4: {base}/图标名.png                    旧格式 PNG
Level 5: {base}/图标名.webp                   战备图标 WebP
```

> **关键陷阱**：Level 3 的缩略图可能只有 814B / 126×126 — 这是 M-102 图片故障的根因。新增/修复图片时必须用 PIL 检查实际分辨率。

## HTML 关键位置索引

| 文件 | 行号约 | 内容 | 搜索关键词 |
|------|--------|------|-----------|
| loadout-visual.html | 4078 | `DATA_VERSION` 版本戳（改图片后必须 bump） | `DATA_VERSION = '` |
| loadout-visual.html | 5700 | `weaponImageMap` 开始 | `const weaponImageMap` |
| loadout-visual.html | 6216 | `stratagemImageMap`（全局）开始 | `const stratagemImageMap` |
| loadout-visual.html | 6617 | `SELENESTICA_MANUAL_ALIASES` 开始 | `SELENESTICA_MANUAL_ALIASES` |
| loadout-visual.html | ~8848 | `generateMultiLoadouts()` 多套配装生成 | `generateMultiLoadouts` |
| loadout-visual.html | ~6171 | `renderMissionDetails()` 任务详情 | `renderMissionDetails` |
| loadout-visual.html | ~6553 | `initCollapsiblePanels()` 面板折叠 | `initCollapsiblePanels` |
| loadout-visual.html | ~11698 | `stratagemImageMap`（IIFE 副本） | TrainerApp 作用域内搜索 |
| stratagem-trainer.html | 1085 | `FACTION_CODES` 战线专属战备代码 | `FACTION_CODES` |
| stratagem-trainer.html | 1094 | `getEffectiveCode()` 代码获取 | `getEffectiveCode` |
| stratagem-trainer.html | 1938 | `setFaction()` 战线切换 | `setFaction` |

## 任务 JSON 特殊字段

```jsonc
{
  "main": {
    "items": [
      {
        "name": "传播民主",
        "tags": ["commando"],              // 标签组
        "faction": "all",
        "minLevel": 1, "maxLevel": 10
      }
    ]
  },
  "tactical": {
    "items": [
      {
        "name": "增援舱",
        "requiresMainTag": "commando",     // 仅当主任务有该标签时显示
        "faction": "all"
      }
    ]
  }
}
```

**双角色任务**（自动检测）：低难度主线 + 高难度支线的任务在 JSON 两边同名，前端自动交叉引用标记。当前 7 个：终止非法广播、传播民主、地质勘探、发射 ICBM、上传逃生舱数据、净化孵化场、摧毁传输网络。

## 已知故障历史（避免重复踩坑）

| 故障 | 根因 | 修复 |
|------|------|------|
| M-102 显示破碎图 | Level 3 sel_equip_webp 缩略图（814B）抢占 | 覆盖正确图片 + SELENESTICA_MANUAL_ALIASES 补 M-102 Gunner FRV |
| M-103 显示 FRV 图 | 错误 alias 映射 | 删除错误 alias |
| JS SyntaxError | Edit 工具吞掉闭合 `}` | 每次 Edit 后 `node -e "new Function(...)"` 检查 |
| 浏览器显示旧数据 | DATA_VERSION 没变 | bump 版本号 + Ctrl+Shift+R |

## 交叉引用

- 如需**人设 / 语气 / 沟通风格** → 参考 `general-blasc-persona`
- 如需**操作流程 / 工作指南 / 子 Skill 调度** → 参考 `helldivers2-ops-guide`
