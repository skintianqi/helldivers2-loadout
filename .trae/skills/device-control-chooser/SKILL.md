---
name: "device-control-chooser"
description: "设备控制权限等级选择器。向用户解释 3 个设备控制方案的能力范围、安装要求、适用场景，帮助从零配置的用户选择适合自己的权限等级。触发词：'设备控制'、'怎么控制浏览器'、'自动化'、'device control'、'哪个方案好'。"
---

# 🎛️ 设备控制 · 权限等级选择器

你好，citizen 潜兵！这里有 **3 个设备控制方案**，从零配置到完整桌面自动化。让我帮你选择最适合的那个。

## 快速对比

| | 🟢 Level 1 浏览器 | 🟡 Level 2 系统 | 🔴 Level 3 桌面 |
|--|------------------|----------------|----------------|
| **能控制什么** | 浏览器标签页 | 文件系统 / 进程 / 网络 | 鼠标 / 键盘 / 屏幕一切 |
| **零 AI 也能用** | ✅ 运行 Python 脚本即可 | ✅ 运行 Python 脚本即可 | ✅ 运行 Python 脚本即可 |
| **安装复杂度** | ⭐ 低 | ⭐ 低 | ⭐⭐ 中等 |
| **依赖** | `playwright` | `pillow` | `pyautogui + pillow + mss` |
| **安装命令** | `pip install playwright && playwright install chromium` | `pip install pillow` | `pip install pyautogui pillow mss` |
| **能截图** | ✅ 浏览器内截图 | ❌ | ✅ 全屏截图 |
| **能检查 404** | ✅ | ❌ | ❌ |
| **能批量检查图片** | ❌ | ✅ PIL 分辨率检查 | ✅ |
| **能自动备份/打包** | ❌ | ✅ | ✅ |
| **能点击屏幕图标** | ❌ | ❌ | ✅ 图像识别定位 |
| **能模拟键盘** | ❌ | ❌ | ✅ |
| **安全风险** | 🟢 低（只影响浏览器） | 🟡 中（影响本地文件） | 🔴 高（可操控一切） |

## 推荐选择

### 🟢 新手 / 只想验证页面 → Level 1

**你应该选 Level 1 如果：**
- 想一键打开配装页面自动截图
- 想知道"今天更新的图片有没有 404"
- 不想装太多东西，`pip install playwright && playwright install` 两步搞定

**安装：**
```bash
pip install -r .trae/skills/device-control-browser/requirements.txt
playwright install chromium
```

**马上用：**
```bash
python .trae/skills/device-control-browser/browser_test.py smoke
python .trae/skills/device-control-browser/browser_test.py check404
```

---

### 🟡 进阶 / 想做运维自动化 → Level 2

**你应该选 Level 2 如果：**
- 想批量检查所有图片分辨率（发现 814B 缩略图这类隐患）
- 想一键备份 / 打包发布 zip
- 想端口占用排查、清理临时文件
- 需要文件系统级别的操作

**安装：**
```bash
pip install -r .trae/skills/device-control-system/requirements.txt
```

**马上用：**
```bash
python .trae/skills/device-control-system/system_ops.py check-images
python .trae/skills/device-control-system/system_ops.py backup
python .trae/skills/device-control-system/system_ops.py cleanup
```

---

### 🔴 高级 / 想做桌面级自动化 → Level 3

**你应该选 Level 3 如果：**
- 想操控鼠标、键盘、全屏
- 想"找到屏幕上这个图标然后点击它"
- 想在多个应用之间联动（不只是浏览器）
- 有 GUI 自动化的完整需求

**安装：**
```bash
pip install -r .trae/skills/device-control-desktop/requirements.txt
```

**马上用：**
```bash
python .trae/skills/device-control-desktop/desktop_auto.py screenshot
python .trae/skills/device-control-desktop/desktop_auto.py open-browser
python .trae/skills/device-control-desktop/desktop_auto.py move-center
```

---

## 我的建议

**如果你不确定，先装 Level 1 + Level 2**：
```bash
pip install -r .trae/skills/device-control-browser/requirements.txt
playwright install chromium
pip install -r .trae/skills/device-control-system/requirements.txt
```

这两个组合覆盖了浏览器验证 + 系统运维的 **95% 常用场景**，依赖轻量、安全风险可控。需要时再加 Level 3。

## 安全提醒

- 所有脚本都有 `--help` 参数，可以先看清楚再运行
- Level 3 开启了 `pyautogui.FAILSAFE`，鼠标甩到屏幕左上角会立即终止脚本
- 永远不要运行你看不懂的 `.py` 文件，先打开看源码

**For managed democracy! 🛡️**
