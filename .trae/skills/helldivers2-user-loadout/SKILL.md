---
name: "helldivers2-user-loadout"
description: "用户自定义配装喜好管理。增删改查 zh-stats/user-loadouts-用户配装.json，配装按战线分组（terminids/automatons/illuminate）。触发词：'我的配装'、'加一套'、'保存配装'、'编辑配装'、'删除配装'、'配装喜好'。"
---

# 🛡️ 用户自定义配装喜好管理

帮助用户增删改查自己的配装喜好。保存后打开网页，配装 Tab 首位自动显示用户配装。

## 数据文件

```
zh-stats/user-loadouts-用户配装.json    ← 唯一数据源（UTF-8 BOM）
```

## JSON 结构

```json
{
  "terminids": [    // 终结族战线的配装
    { "name": "配装名", "source": "我自己", "build": {...}, "notes": "说明" }
  ],
  "automatons": [], // 机器人战线
  "illuminate": [], // 光能族战线
  "all": []         // 所有战线通用（可选）
}
```

## build 字段格式（7 槽位）

| 字段 | 说明 | 示例 |
|------|------|------|
| `main` | 主武器 | `"R-36 爆裂铳"` |
| `secondary` | 副武器 | `"GP-20 最后通牒"` |
| `grenade` | 投掷物 | `"G-4 毒气榴弹"` |
| `support` | 支援武器（槽1） | `"无后坐力炮"` |
| `backpack` | 背包（槽2） | `"无后座背包"` |
| `stratagems` | 战备槽3-4 | `["\"飞鹰\"500KG炸弹", "毒气地雷"]` |

⚠️ 支持多备选项格式：`"R-36 爆裂铳 / AR-23 解放者"` — 前端会随机选一个。

## 操作流程

### 添加一套配装

```
用户说："我打终结族喜欢用 R-36 + 最后通牒 + 毒气榴弹 + 无后坐力炮 + 无后座背包 + 飞鹰500KG + 毒气地雷"

AI 执行：
1. 读取 user-loadouts-用户配装.json（utf-8-sig）
2. 找到 terminids 数组，push 新条目：
   {
     "name": "用户可能会起的名字，或 AI 建议一个",
     "source": "我自己",
     "build": { "main": "...", "secondary": "...", ... },
     "notes": "可以空"
   }
3. 写回文件（加回 UTF-8 BOM）
4. 告诉用户：✅ 已保存，刷新网页即可看到
```

### 列出我的配装

```
用户说："看看我保存了哪些配装"

AI 执行：
1. 读取 user-loadouts-用户配装.json
2. 按战线分组打印：
   🐛 终结族（2套）
     1. 我的速通流 — R-36 + 最后通牒 + ...
     2. 毒烟轮椅 — PLAS-1 + 补包 + ...
   🤖 机器人（1套）
     ...
```

### 编辑/删除

```
用户说："把终结族的第二套配装改成主武器用 PLAS-1"
AI → 定位 terminids[1] → 修改 build.main → 写回

用户说："删除我存的第三套"
AI → 先列出来让用户确认 → splice → 写回
```

## Python 校验脚本

写文件后务必执行：

```bash
py -3 -c "
import json, codecs
path = 'zh-stats/user-loadouts-用户配装.json'
with codecs.open(path, 'r', 'utf-8-sig') as f:
    data = json.load(f)
with codecs.open(path, 'w', 'utf-8-sig') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print('✅ JSON 语法 OK，UTF-8 BOM 已保留')
"
```

## 装备名称查找

用户说"激光大炮"你不确定全名？查对应 JSON：

| 要找 | 查文件 |
|------|--------|
| 武器（主/副） | `zh-stats/weapon-武器.json` |
| 战备 | `zh-stats/stratagem-战备.json` |
| 投掷物 | `zh-stats/weapon-武器.json`（`type: 'throwable'`） |
| 支援武器/背包 | `zh-stats/stratagem-战备.json`（`displayType` 区分） |

## 前端显示

保存后，用户刷新网页：
- 多套配装 Tab **首位**显示 🛡️ **用户配装**
- 来源标注"我的配装"
- 算法推荐降级为备选（当用户有配装时）

## 与其他 Skill 配合

- **general-blasc-persona**：所有对话用 General Blasc 语气
- **helldivers2-project-guide**：装备名称不确定时查项目知识
- **helldivers2-ops-guide**：JSON 写回流程参考 ops-guide 的校验脚本
