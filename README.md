# Helldivers 2 配装推荐系统 v5.0

> Super Earth Managed Democracy · 超级地球真理部出品

一个**本地运行**的 Helldivers 2 装备配装推荐网页应用。根据选择的战线、难度、任务自动生成最优配装方案，支持保存自定义配装、战备训练、敌人情报查询。

---

## 下载方式

### 推荐：Gitee Release（国内高速 + 显示大小）
国内用户请从 Gitee Release 下载预打包 ZIP，下载速度比 GitHub 快 10-50 倍，且**明确显示文件大小**：

> https://gitee.com/chenkaiyugitee/helldivers2-loadout/releases

Release 包含轻量版 ZIP（~33 MB，仅 WebP 图片，解压即用）。

### 需要完整 PNG 素材？
Release 附件限制 100 MB，原始 PNG 素材（~300 MB）通过 **Git Clone** 获取：
```bash
# Gitee（推荐，国内快）
git clone https://gitee.com/chenkaiyugitee/helldivers2-loadout.git

# GitHub（海外速度可能较慢）
git clone https://github.com/skintianqi/helldivers2-loadout.git
```
Clone 后自动包含全部源码 + WebP 图片 + 原始 PNG 高清素材 + AI Skill 指令包。

### 从仓库页面点 "Code → Download ZIP"？
不推荐。这种方式**不显示 ZIP 大小**，且 GitHub 在国内速度不稳定。**请优先用上面的 Release 方式**。

---

## 快速启动

### 方法 1：一键启动脚本（推荐）
双击 **`启动配装系统.bat`** 或 **`启动配装系统.ps1`**，浏览器自动打开。

### 方法 2：手动启动
```bash
# 进入项目目录
cd "超级地球真理部"

# 启动本地 HTTP 服务器（端口 8080）
python serve.py

# 浏览器访问
# http://localhost:8080/loadout-visual.html
```

> ⚠️ **为什么要服务器？** 因为保存自定义配装功能需要 HTTP POST，直接双击 HTML 文件（`file://`）会失败。

---

## 🎮 核心功能

### 1. 配装推荐（主页面）
- **战线选择**：终结族 / 机器人 / 光能族
- **难度选择**：N1-N10（Trivial → Super Helldive）
- **任务选择**：从主任务下拉列表选择
- **战术目标**：多选 Chips 自动筛选
- **推荐引擎**：基于敌人类型、任务需求自动计算最优搭配
- **来源切换**：`🛡 我的配装` / `📺 攻略配装`

### 2. 用户自定义配装
- 浏览配装 → 点击 **💾 保存为我的配装** → 输入名称
- 数据持久化到 `zh-stats/user-loadouts-用户配装.json`
- 每个战线独立保存多个配装
- 支持覆盖同名、删除操作

### 3. 战备激活码训练
- 点击顶部 Tab **🎯 战备训练** 进入
- 支持战线专属代码（SSSD Delivery 在不同战线代码不同）
- 练习模式 / 挑战模式

### 4. 敌人情报库
- 点击顶部 Tab **👾 敌人情报库** 进入
- 按战线筛选敌人类型
- 显示弱点、推荐护甲、应对策略

---

## 🤖 AI 智能助手（可选）

项目内的 `.trae/skills/` 目录包含一组**技能指令包**，可以让 AI 助手帮你操作项目——一句话更新数据、保存配装、诊断图片问题、管理 Skill 开关等。这些 Skill **不是 Trae 独占的**，任何支持 Agent/Skill 目录约定的 AI IDE 都能用。

### 支持的 AI IDE

| IDE | 类型 | 下载地址 | Skill 目录 |
|-----|------|---------|-----------|
| **Trae** | 免费国产 | [trae.ai](https://www.trae.ai) | `.trae/skills/` |
| **Cursor** | 免费试用 | [cursor.com](https://www.cursor.com) | `.cursor/skills/`（同 Trae 格式，复制即可） |
| **Copilot Workspace** | 免费 | [copilotworkspace.github.com](https://copilotworkspace.github.com) | `.github/skills/`（需适配） |
| **Claude Code** | 终端 | [docs.anthropic.com](https://docs.anthropic.com/en/docs/claude-code/overview) | 直接读取 `.trae/skills/` 下的 Markdown |
| **Gemini CLI** | 终端 | [ai.google.dev/gemini-cli](https://ai.google.dev/gemini-cli) | 自定义配置 |

> 💡 **兼容提示**：所有 Skill 都是纯 Markdown 文本。如果你的 AI IDE 不识别 `.trae/skills/` 目录，直接让 AI 读这些 SKILL.md 文件的内容复制到自己的配置里即可。

### 快速上手

安装任意一个 AI IDE → 打开项目目录 → 直接对 AI 说：

```
skill 管理                  → 查看/启用/禁用技能
更新游戏数据                → 自动抓取 wiki 最新武器/战备/任务
我的配装                    → 查看、保存、删除自定义配装
图片不对                    → 诊断图片映射问题并修复
```

### 推荐启用的核心 Skill

| Skill | 作用 | 推荐度 |
|-------|------|--------|
| `general-blasc-persona` | AI 用 Blasc 将军语气回答（可关） | ⭐⭐⭐ |
| `helldivers2-data-updater` | 一句话更新 wiki 数据到 JSON | ⭐⭐⭐ |
| `helldivers2-user-loadout` | AI 帮你增删改查自定义配装 | ⭐⭐⭐ |
| `skill-manager` | 控制其他 Skill 的启用/禁用 | ⭐⭐ |
| `helldivers2-project-guide` | AI 理解项目架构（自动加载） | ⭐⭐ |
| `helldivers2-image-fixer` | 图片诊断修复 | 按需 |
| `device-control-*` | 浏览器/系统/桌面自动化 | 按需 |

### Skill 管理

直接对 AI 说「skill 管理」，它会列出所有 Skill 状态。通过把 Skill 文件夹**移动到** `.trae/skills/_disabled/` 即可禁用，**移回** `.trae/skills/` 即可启用。**不需要改任何代码**。

> ⚠️ Skill 变更后需要**重新开一个对话**或**重启 IDE** 才会生效。

---

## 📦 项目结构

```
超级地球真理部/
├── loadout-visual.html        # ⭐ 核心应用（单文件 SPA，560KB）
├── stratagem-trainer.html     # 战备激活码训练器（独立页面）
├── serve.py                   # 本地 HTTP 服务器（含 API 端点）
├── version.json               # 版本号
│
├── 启动配装系统.bat            # Windows 一键启动
├── 启动配装系统.ps1            # PowerShell 启动脚本
│
├── zh-stats/                  # 📂 中文数据（带 UTF-8 BOM）
│   ├── 武器数据.json
│   ├── 战备数据.json
│   ├── 任务数据.json
│   ├── 敌人数据.json
│   ├── 用户配装.json          # ⭐ 你的自定义配装自动保存到这里
│   └── ...
│
├── images/                    # 📂 图片资源（战备图标、武器图）
│
├── .trae/skills/              # 📂 AI 助手技能（AI IDE 自动加载）
│   ├── general-blasc-persona/     # Blasc 将军人格
│   ├── helldivers2-data-updater/  # 一句话更新游戏数据
│   ├── helldivers2-image-fixer/   # 图片诊断修复
│   ├── helldivers2-user-loadout/  # 自定义配装管理
│   ├── helldivers2-project-guide/ # 项目架构知识库
│   ├── helldivers2-ops-guide/     # 标准化操作流程
│   ├── skill-manager/             # ⭐ Skill 启用/禁用管理
│   ├── device-control-browser/    # 浏览器自动化
│   ├── device-control-system/     # 系统设备控制
│   ├── device-control-desktop/    # 桌面自动化
│   └── _disabled/                 # 被禁用的 Skill 移到这里
│
└── README.md                  # 本文件
```

---

## 📡 API 端点（serve.py 提供）

| 方法 | 路径 | 用途 |
|------|------|------|
| GET | `/` | 返回 loadout-visual.html |
| GET | `/zh-stats/*.json` | 返回中文数据文件（gzip 压缩） |
| GET | `/images/*` | 返回图片资源 |
| **POST** | `/api/user-loadouts` | 保存一套自定义配装 |
| **DELETE** | `/api/user-loadouts?faction=xxx&name=xxx` | 删除一套自定义配装 |

### POST 请求示例
```bash
curl -X POST http://localhost:8080/api/user-loadouts \
  -H "Content-Type: application/json" \
  -d '{
    "faction": "terminids",
    "name": "我的终结族速通",
    "source": "我自己",
    "build": {
      "main": "R-36 爆裂铳",
      "secondary": "GP-20 最后通牒",
      "grenade": "G-4 毒气榴弹",
      "stratagems": ["\"飞鹰\"500KG炸弹", "毒气地雷"]
    }
  }'
```

---

## 🔧 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| 前端 | 原生 HTML/CSS/JS（SPA） | 单文件 560KB，无构建工具 |
| 后端 | Python http.server | serve.py 自带 API 端点 |
| 数据 | JSON（UTF-8 BOM） | zh-stats/ 目录 |
| 图片 | WebP（主）+ PNG（备份）+ SVG | images/ 目录，HTML 自动优先 WebP |
| AI | Markdown Skills | .trae/skills/ 下纯文本指令包 |

---

## ⚠️ 常见问题

**Q: 双击 HTML 文件打不开？**
A: 必须通过 `python serve.py` 启动 HTTP 服务器，或用 `启动配装系统.bat`。

**Q: 保存配装时报错？**
A: 检查 serve.py 是否在运行（看任务管理器里有没有 python.exe）。

**Q: AI 说了 Skill 但没反应？**
A: 确认使用的 IDE 支持 Skills（Trae / Cursor / Claude Code）。如果是其他 IDE，把 `.trae/skills/` 里的 SKILL.md 内容手动粘贴给 AI 即可。

**Q: Skill 禁用后没生效？**
A: AI IDE 需要**重新开一个对话**或**重启**才会重新加载 Skill 目录。

**Q: 游戏更新了新武器/战备？**
A: 对 AI 说「更新游戏数据」，或手动编辑 `zh-stats/` 下的对应 JSON 文件。

**Q: 端口 8080 被占用？**
A: 编辑 serve.py 第 12 行 `PORT = 8080` 改成其他值（如 8081），同时改启动脚本里的 URL。

---

## 🎖 致谢

- [helldivers.wiki.gg](https://helldivers.wiki.gg) — 游戏数据来源
- 所有 B 站 UP 主（阿-龙门、上官筱幽、Ac小程哥）的实战配装分享
- Super Earth Managed Democracy — 真理部永垂不朽！

---

## © 版权

© 2026 **skintianqi** · 本项目由作者独立开发维护，转载请注明出处。
