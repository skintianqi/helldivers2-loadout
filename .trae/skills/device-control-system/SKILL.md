---
name: "device-control-system"
description: "权限等级 🟡：系统设备控制。使用 Python 标准库 + Pillow 实现图片批量检查、自动备份、服务器启停、端口排查、批量文件操作。零 AI 依赖，纯 Python CLI。安装: `pip install -r requirements.txt`"
---

# 🟡 系统设备控制 · 权限等级 2

中等能力方案，**操控本地文件系统、进程、网络端口**。包含 Level 1 的全部能力 + 系统级权限。

## 安装（从零开始）

```bash
pip install -r .trae/skills/device-control-system/requirements.txt
```

> 依赖极简：只有 Pillow（图片检查），其余全部 Python 标准库。

## 快速使用

```bash
# 检查所有图片分辨率（自动识别 814B 这类破损缩略图）
python .trae/skills/device-control-system/system_ops.py check-images

# 自动备份项目（时间戳目录）
python .trae/skills/device-control-system/system_ops.py backup

# 一键打包发布 zip
python .trae/skills/device-control-system/system_ops.py pack --out release.zip

# 端口占用排查
python .trae/skills/device-control-system/system_ops.py port-check --port 8080

# 清理临时文件
python .trae/skills/device-control-system/system_ops.py cleanup
```

## 命令参数

| 子命令 | 说明 |
|--------|------|
| `check-images` | PIL 遍历 images/ 下所有图片，标记分辨率 < 400px 的缩略图 |
| `backup` | 创建时间戳备份目录（自动排除 backups/temps） |
| `pack` | 打包项目为 zip（排除指定模式） |
| `port-check` | 检查指定端口是否被占用 |
| `kill-port` | 强制释放被占用的端口 |
| `cleanup` | 清理 `_*.py`、`fix_plan.txt` 等临时文件 |
| `json-verify` | 校验 zh-stats/ 下所有 JSON 语法 + UTF-8 BOM |
| `serve` | 启动服务器（前台运行，Ctrl+C 停止） |

## 与 AI IDE 配合（可选）

触发词："备份"、"打包"、"清理"、"检查图片"、"端口占用"、"JSON 校验"。AI 会自动运行脚本并读取结果。

## 能力边界

| ✅ 能做 | ❌ 不能做 |
|--------|----------|
| 读写文件、批量重命名 | 操控鼠标键盘 |
| 启停进程、端口管理 | 点击浏览器元素（需 Level 1） |
| 图片 PIL 检查、压缩 | 识别屏幕内容（需 Level 3） |
| JSON 校验、Git 操作 | 跨应用联动 |

## 升级路径

需要完整桌面自动化？升级到 🔴 `device-control-desktop`
不知道选哪个？参考 `device-control-chooser`
