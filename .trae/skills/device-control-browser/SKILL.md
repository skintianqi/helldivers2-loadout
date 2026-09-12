---
name: "device-control-browser"
description: "权限等级 🟢：浏览器控制。使用 Playwright 自动打开配装页面、截图验证、检查图片 404、模拟 Tab 切换。适合从零配置用户：运行 `pip install -r requirements.txt && playwright install` 后直接用 `python browser_test.py`。无需 Trae/Cursor 等 AI IDE。"
---

# 🟢 浏览器控制 · 权限等级 1

最轻量的设备控制方案，**只操控浏览器**。适合新手入门。

## 安装（从零开始）

```bash
# 1. 安装 Python 依赖
pip install -r .trae/skills/device-control-browser/requirements.txt

# 2. 下载 Playwright 浏览器内核（首次 ~150MB，只需要执行一次）
playwright install chromium
```

## 快速使用

```bash
# 冒烟测试：启动服务器 → 打开三个 Tab → 截图保存
python .trae/skills/device-control-browser/browser_test.py smoke

# 图片 404 检查
python .trae/skills/device-control-browser/browser_test.py check404

# 完整视觉回归截图
python .trae/skills/device-control-browser/browser_test.py fullshot --out ./screenshots/

# 指定端口
python .trae/skills/device-control-browser/browser_test.py smoke --port 8080
```

## 命令参数

| 子命令 | 说明 |
|--------|------|
| `smoke` | 启动服务器 → 打开页面 → 截图验证三 Tab 显示正常 |
| `check404` | 遍历 Network 请求，找出所有失败的图片资源 |
| `fullshot` | 对三个 Tab 完整渲染截图，保存到指定目录 |
| `tabtest` | 逐个点击 Tab，验证切换无报错 |
| `screenshot` | 单页截图（可自定义 URL） |

## 与 AI IDE 配合（可选）

如果你安装了 Trae / Cursor / Claude Code，AI 可以自动调用这些命令。触发词："验证"、"截图"、"404"、"检查图片"、"smoke test"。

AI 会：
1. 检测 Playwright 是否已安装
2. 如未安装，自动执行 `pip install playwright && playwright install chromium`
3. 运行对应的 Python 脚本
4. 读取输出报告并给出结论

## 能力边界

| ✅ 能做 | ❌ 不能做 |
|--------|----------|
| 打开 URL、点击元素 | 操控鼠标键盘 |
| 截图、检查 Network | 读写本地文件 |
| 填写表单、下拉选择 | 启动/停止服务器（需要 Level 2） |
| 拦截请求、检查响应码 | 操控非浏览器应用 |

## 升级路径

需要系统级文件操作？升级到 🟡 `device-control-system`
需要完整桌面自动化？升级到 🔴 `device-control-desktop`
不知道选哪个？参考 `device-control-chooser`
