---
name: "device-control-desktop"
description: "权限等级 🔴：完整桌面自动化。使用 PyAutoGUI 控制鼠标键盘、全屏截图、定位并点击任意 GUI 元素。包含 Level 1 + Level 2 全部能力。安装: `pip install -r requirements.txt` ⚠️ 建议同时安装 Level 1 + Level 2 脚本获得完整功能。"
---

# 🔴 桌面自动化 · 权限等级 3

**最强大**方案，操控完整的鼠标、键盘、屏幕。**包含 Level 1 + Level 2 的全部能力**。

## 安装（从零开始）

```bash
pip install -r .trae/skills/device-control-desktop/requirements.txt
```

> ⚠️ 仅支持 Windows / macOS / Linux GUI 桌面。需要图形环境（不能是纯 SSH）。
> ⚠️ macOS 首次运行需在「系统设置 → 隐私与安全 → 辅助功能」授权 Python。

## 快速使用

```bash
# 全屏截图
python .trae/skills/device-control-desktop/desktop_auto.py screenshot --out desktop.png

# 自动打开浏览器（Edge/Chrome）并访问配装系统
python .trae/skills/device-control-desktop/desktop_auto.py open-browser

# 移动鼠标到屏幕中心
python .trae/skills/device-control-desktop/desktop_auto.py move-center

# 点击屏幕坐标 (500, 300)
python .trae/skills/device-control-desktop/desktop_auto.py click --x 500 --y 300

# 在屏幕上输入文字
python .trae/skills/device-control-desktop/desktop_auto.py type --text "Hello Super Earth!"

# 查找配装系统图标并点击（需要图标模板图片）
python .trae/skills/device-control-desktop/desktop_auto.py find-click --template ./icon.png
```

## 命令参数

| 子命令 | 说明 |
|--------|------|
| `screenshot` | 全屏截图（mss 高性能） |
| `click` | 点击屏幕坐标 |
| `double-click` | 双击 |
| `right-click` | 右键 |
| `move` | 移动鼠标到坐标 |
| `move-center` | 移动到屏幕中心 |
| `drag` | 拖拽（从 x1,y1 到 x2,y2） |
| `type` | 键盘输入文字 |
| `hotkey` | 组合键（如 `ctrl,c`、`ctrl,shift,r`） |
| `scroll` | 滚轮（正数上滚，负数下滚） |
| `open-browser` | 打开默认浏览器并导航到配装系统 |
| `find-click` | 屏幕图像识别 → 定位并点击（需模板图片） |

## 与 AI IDE 配合（可选）

触发词："自动点击"、"打开浏览器"、"桌面截图"、"图像识别"、"移动鼠标"。

AI 可以根据这个 Skill 的指引，通过 mcp_Playwright（如果可用）或直接调用 PyAutoGUI 实现完整的桌面自动化流程。

## 安全须知

| ⚠️ 必须遵守 |
|------------|
| 桌面自动化权限极高，可操控一切。建议测试时先 `pyautogui.FAILSAFE = True`，把鼠标甩到屏幕左上角立即终止 |
| 不要运行未知来源的 `.py` 文件 |
| AI 可能误判坐标 — 执行 `click` / `drag` 前先 `screenshot` 确认位置 |

## 能力边界

| ✅ 能做 | ❌ 不能做 |
|--------|----------|
| 鼠标移动/点击/拖拽 | 控制其他电脑（本机独占） |
| 键盘输入/组合键 | OCR 文字识别（需额外安装 pytesseract） |
| 全屏截图/区域截图 | 绕过系统 UAC 弹窗 |
| 图像识别（定位图标） | 后台无图形环境运行 |

## 升级路径

3 个等级已全部解锁！如需更高级功能（OCR、跨设备），可自行扩展。
不知道选哪个？参考 `device-control-chooser`
