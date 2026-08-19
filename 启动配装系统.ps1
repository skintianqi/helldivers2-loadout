#Requires -Version 5.1
<#
.SYNOPSIS
  Helldivers 2 配装推荐系统 - PowerShell 一键启动脚本
.DESCRIPTION
  启动本地 HTTP 服务器并自动打开浏览器访问配装推荐页面
#>

param(
    [int]$Port = 8080,
    [switch]$NoAutoOpenBrowser
)

$ErrorActionPreference = 'Stop'

# --- 设置控制台为 UTF-8，确保中文显示正常 ---
try {
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    [Console]::InputEncoding = [System.Text.Encoding]::UTF8
    $OutputEncoding = [System.Text.Encoding]::UTF8
} catch {}
# 确保 Python 以 UTF-8 输出
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'

# --- 切换到脚本所在目录 ---
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -LiteralPath $ScriptDir

Write-Host ""
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "  Helldivers 2 - 配装推荐系统" -ForegroundColor Yellow
Write-Host "  PowerShell 启动器" -ForegroundColor Gray
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "工作目录: $ScriptDir" -ForegroundColor Gray
Write-Host ""

# --- 检查 Python ---
function Find-Python {
    $candidates = @('py', 'python', 'python3')
    foreach ($cmd in $candidates) {
        $exe = Get-Command $cmd -ErrorAction SilentlyContinue
        if ($exe) {
            # py launcher 需要加 -3 参数
            if ($cmd -eq 'py') {
                return @{ Command = 'py'; Args = @('-3') }
            }
            return @{ Command = $cmd; Args = @() }
        }
    }
    return $null
}

$py = Find-Python
if (-not $py) {
    Write-Host "[错误] 未检测到 Python 3 !" -ForegroundColor Red
    Write-Host ""
    Write-Host "请先下载并安装 Python 3.9+:  https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "安装时必须勾选  [X] Add Python to PATH" -ForegroundColor Yellow
    Read-Host "按回车键退出"
    exit 1
}

Write-Host "[OK] 使用: $($py.Command) $($py.Args -join ' ')" -ForegroundColor Green

# --- 检查 serve.py ---
if (-not (Test-Path -LiteralPath (Join-Path $ScriptDir 'serve.py') -PathType Leaf)) {
    Write-Host "[错误] 未找到 serve.py，请确保本脚本与 serve.py 同目录" -ForegroundColor Red
    Read-Host "按回车键退出"
    exit 2
}

# --- 检查端口占用 ---
$portInUse = Get-NetTCPConnection -LocalPort $Port -ErrorAction SilentlyContinue
if ($portInUse) {
    Write-Host "[警告] 端口 $Port 似乎被占用，启动可能失败。" -ForegroundColor Yellow
    $pids = $portInUse | Select-Object -ExpandProperty OwningProcess -Unique
    Write-Host "       占用进程 PID: $($pids -join ', ')" -ForegroundColor Gray
}

# --- 启动服务器前提示 URL ---
$url = "http://localhost:$Port/loadout-visual.html"
Write-Host ""
Write-Host "页面地址: " -NoNewline
Write-Host $url -ForegroundColor Cyan
if (-not $NoAutoOpenBrowser) {
    Write-Host "服务器启动 1 秒后将自动打开默认浏览器..." -ForegroundColor Gray
}
Write-Host ""
Write-Host "（关闭本窗口或按 Ctrl+C 可停止服务器）" -ForegroundColor Gray
Write-Host ""

# --- 启动 serve.py ---
$allArgs = $py.Args + @('serve.py')
try {
    & $py.Command @allArgs
}
catch {
    Write-Host ""
    Write-Host "[错误] 运行 serve.py 失败: $_" -ForegroundColor Red
}
finally {
    Write-Host ""
    Write-Host "服务器已停止。为了民主！" -ForegroundColor Cyan
}
