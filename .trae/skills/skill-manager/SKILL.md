---
name: "skill-manager"
description: "管理项目 Skill 的启用/禁用、查看状态、启用列表。当用户说「skill 管理」「技能开关」「禁用 skill」「启用 skill」「查看 skill 状态」时调用。"
---

# Skill Manager · 项目技能管理器

让用户可以**不写代码**就控制哪些 Skill 生效。

## 核心原理

Trae 通过 `.trae/skills/` 目录下每个子文件夹的 `SKILL.md` 自动加载 Skill。
把某个 Skill 文件夹**移动到** `.trae/skills/_disabled/` 就等于禁用它；**移回** `.trae/skills/` 就等于重新启用。

### 目录结构

```
.trae/skills/
├── general-blasc-persona/SKILL.md      ← 启用中的 Skill
├── helldivers2-data-updater/SKILL.md   ← 启用中的 Skill
├── skill-manager/SKILL.md              ← 本 Skill（管理自己）
└── _disabled/                          ← 所有被禁用的 Skill 放这里
    └── device-control-desktop/SKILL.md ← 已禁用
```

## 触发词

当用户说以下内容时调用本 Skill：

- 「skill 管理」「管理 skill」
- 「技能开关」「启用/禁用 skill」
- 「禁用 xxx skill」「开启 xxx skill」
- 「查看 skill 状态」「skill 列表」

## 执行流程

### Step 1：列出当前所有 Skill

```powershell
# 列出已启用 Skill（.trae/skills/ 下除 _disabled 外的目录）
Get-ChildItem ".trae/skills" -Directory | Where-Object { $_.Name -ne '_disabled' } | Select-Object -ExpandProperty Name

# 列出已禁用 Skill（.trae/skills/_disabled/ 下的目录）
Get-ChildItem ".trae/skills/_disabled" -Directory -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Name
```

输出给用户一个清晰的表格：

```
✅ 已启用 (10 个)：
   1. general-blasc-persona    — Blasc 将军人格
   2. helldivers2-data-updater  — 数据更新
   ...

❌ 已禁用 (2 个)：
   1. device-control-desktop   — 桌面自动化
   2. device-control-system    — 系统设备控制
```

### Step 2：根据用户操作执行

#### 禁用某个 Skill
```powershell
$skillName = "device-control-desktop"
$enabledPath = ".trae/skills/$skillName"
$disabledPath = ".trae/skills/_disabled/$skillName"
if (Test-Path $enabledPath) {
    Move-Item $enabledPath $disabledPath -Force
    Write-Host "已禁用：$skillName"
}
```

#### 启用某个 Skill
```powershell
$skillName = "device-control-desktop"
$enabledPath = ".trae/skills/$skillName"
$disabledPath = ".trae/skills/_disabled/$skillName"
if (Test-Path $disabledPath) {
    Move-Item $disabledPath $enabledPath -Force
    Write-Host "已启用：$skillName"
}
```

### Step 3：给用户反馈

操作后**自动列出最新状态**，并提醒用户：
> ⚠️ Skill 变更后需要**重新开一个对话**或**重启 Trae** 才能生效。

## 可用 Skill 清单（项目预置）

| 目录名 | 说明 | 是否核心 |
|--------|------|---------|
| `general-blasc-persona` | 布拉斯克将军人格协议 | ⭐ 核心（推荐始终启用） |
| `helldivers2-project-guide` | 项目架构知识库 | ⭐ 核心 |
| `helldivers2-ops-guide` | 标准化操作流程 | ⭐ 核心 |
| `helldivers2-data-updater` | 游戏数据一句话更新 | 功能（按需） |
| `helldivers2-image-fixer` | 图片诊断修复 | 功能（按需） |
| `helldivers2-user-loadout` | 用户配装增删改查 | 功能（按需） |
| `device-control-browser` | 浏览器自动化 | 工具（按需） |
| `device-control-system` | 系统设备控制 | 工具（按需） |
| `device-control-desktop` | 桌面自动化（需 pyautogui） | 工具（按需） |
| `device-control-chooser` | 权限等级选择器 | 工具（按需） |
| `skill-manager` | 本 Skill | ⭐ 核心 |

## 批量操作

用户说「禁用所有 device-control」时：
```powershell
Get-ChildItem ".trae/skills" -Directory |
  Where-Object { $_.Name -like "device-control-*" } |
  ForEach-Object { Move-Item $_.FullName ".trae/skills/_disabled/" -Force }
```

用户说「全部启用」时：
```powershell
Get-ChildItem ".trae/skills/_disabled" -Directory -ErrorAction SilentlyContinue |
  ForEach-Object { Move-Item $_.FullName ".trae/skills/" -Force }
```
