@echo off
setlocal EnableExtensions EnableDelayedExpansion

:: ============================================================
::  Helldivers 2 配装推荐系统 - 一键启动脚本 (Windows)
::  双击本文件即可启动本地服务器并自动打开浏览器
:: ============================================================

chcp 65001 >nul 2>&1
:: 确保 Python 以 UTF-8 输出，避免中文乱码
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
title Helldivers 2 配装推荐系统 - Local Server

:: 切换到脚本所在目录（支持含空格/中文的路径）
cd /d "%~dp0"

echo.
echo ========================================================
echo   Helldivers 2 - 配装推荐系统
echo   启动中...
echo ========================================================
echo.

:: ---------- 检查 Python ----------
set "PY_CMD="

:: 优先尝试 py launcher (Windows 官方推荐, 支持多版本 Python 共存)
where py >nul 2>&1
if %errorlevel% equ 0 (
    set "PY_CMD=py -3"
    goto :found_python
)

:: 回退: 直接 python 命令
where python >nul 2>&1
if %errorlevel% equ 0 (
    set "PY_CMD=python"
    goto :found_python
)

:: 回退: python3
where python3 >nul 2>&1
if %errorlevel% equ 0 (
    set "PY_CMD=python3"
    goto :found_python
)

:: 没找到 Python
echo [错误] 未检测到已安装的 Python 3 !
echo.
echo 请先从以下地址下载并安装 Python 3 (推荐 3.9 或更高版本):
echo    https://www.python.org/downloads/
echo.
echo 安装时请务必勾选:  [X] Add Python to PATH
echo.
pause
exit /b 1

:found_python
echo [OK] 使用 Python 命令: %PY_CMD%
echo.

:: ---------- 检查 serve.py 是否存在 ----------
if not exist "serve.py" (
    echo [错误] 在当前目录下未找到 serve.py 文件!
    echo 当前目录: %cd%
    echo.
    echo 请确保 启动配装系统.bat 和 serve.py 在同一个文件夹中。
    pause
    exit /b 2
)

:: ---------- 启动服务器 ----------
echo 服务器即将启动...
echo   - 配装页面: http://localhost:8080/loadout-visual.html
echo   - 战备训练: http://localhost:8080/stratagem-trainer.html
echo   - 关闭此窗口即可停止服务器
echo.
echo ========================================================
echo.

%PY_CMD% serve.py

:: 如果脚本意外退出, 保留窗口让用户看到错误
echo.
echo [提示] 服务器已退出。按任意键关闭此窗口...
pause >nul
endlocal
