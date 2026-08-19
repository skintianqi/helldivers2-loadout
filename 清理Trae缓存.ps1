# ===== 清理 Trae 缓存和无用数据 =====
# 在 Trae 外部的 PowerShell 终端中运行此脚本
# 右键 -> 使用 PowerShell 运行，或在终端中执行: powershell -ExecutionPolicy Bypass -File "清理Trae缓存.ps1"

$ErrorActionPreference = "SilentlyContinue"
$totalFreed = 0

function Clean-Dir($path, $label) {
    if (Test-Path $path) {
        $size = (Get-ChildItem $path -Recurse -File -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum
        $sizeMB = [math]::Round($size / 1MB, 1)
        Remove-Item "$path\*" -Recurse -Force -ErrorAction SilentlyContinue
        $remaining = (Get-ChildItem $path -Recurse -File -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum
        $freedMB = [math]::Round(($size - $remaining) / 1MB, 1)
        $script:totalFreed += $freedMB
        $status = if ($freedMB -gt 0) { "已清理 $freedMB MB" } else { "无需清理或被锁定" }
        Write-Host "[$status] $label ($sizeMB MB -> $([math]::Round($remaining/1MB,1)) MB)" -ForegroundColor $(if ($freedMB -gt 0) {'Green'} else {'Gray'})
    }
}

Write-Host "`n========== Trae 缓存清理 ==========" -ForegroundColor Cyan
Write-Host "开始时间: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')`n"

# --- Trae CN ---
$traeCN = "C:\Users\Asus\AppData\Roaming\Trae CN"
Write-Host "--- Trae CN ---" -ForegroundColor Yellow
Clean-Dir "$traeCN\logs" "日志文件"
Clean-Dir "$traeCN\Crashpad" "崩溃转储"
Clean-Dir "$traeCN\Cache" "常规缓存"
Clean-Dir "$traeCN\GPUCache" "GPU缓存"
Clean-Dir "$traeCN\Code Cache" "代码缓存"
Clean-Dir "$traeCN\DawnGraphiteCache" "图形缓存"
Clean-Dir "$traeCN\DawnWebGPUCache" "WebGPU缓存"
Clean-Dir "$traeCN\WebStorage" "Web存储"
Clean-Dir "$traeCN\CachedProfilesData" "配置文件缓存"
Clean-Dir "$traeCN\CachedData" "编译缓存"
Clean-Dir "$traeCN\VideoDecodeStats" "视频解码统计"
Clean-Dir "$traeCN\Partitions" "Web分区数据"

# --- TRAE SOLO CN ---
$soloCN = "C:\Users\Asus\AppData\Roaming\TRAE SOLO CN"
Write-Host "`n--- TRAE SOLO CN ---" -ForegroundColor Yellow
Clean-Dir "$soloCN\logs" "日志文件"
Clean-Dir "$soloCN\Cache" "常规缓存"
Clean-Dir "$soloCN\GPUCache" "GPU缓存"
Clean-Dir "$soloCN\Code Cache" "代码缓存"
Clean-Dir "$soloCN\DawnGraphiteCache" "图形缓存"
Clean-Dir "$soloCN\DawnWebGPUCache" "WebGPU缓存"
Clean-Dir "$soloCN\WebStorage" "Web存储"
Clean-Dir "$soloCN\CachedData" "编译缓存"

# --- .trae-cn ---
$traeHome = "C:\Users\Asus\.trae-cn"
Write-Host "`n--- .trae-cn ---" -ForegroundColor Yellow
Clean-Dir "$traeHome\trae-browser-screenshots" "浏览器截图缓存"

# --- 工作区存储（workspaceStorage）---
Write-Host "`n--- 工作区存储 ---" -ForegroundColor Yellow
Clean-Dir "$traeCN\User\workspaceStorage" "工作区缓存"

# --- 文件历史（History）---
Clean-Dir "$traeCN\User\History" "文件编辑历史"

# --- 旧项目记忆（保留当前项目）---
Write-Host "`n--- 清理旧项目记忆 ---" -ForegroundColor Yellow
$memProjects = "$traeHome\memory\projects"
$currentProject = "-d-Trae-work----------p2-c5d4def19df6413a9cf9"
if (Test-Path $memProjects) {
    Get-ChildItem $memProjects -Directory | Where-Object { $_.Name -ne $currentProject } | ForEach-Object {
        $sz = [math]::Round((Get-ChildItem $_.FullName -Recurse -File | Measure-Object -Property Length -Sum).Sum / 1MB, 1)
        Remove-Item $_.FullName -Recurse -Force -ErrorAction SilentlyContinue
        $script:totalFreed += $sz
        Write-Host "[已清理 $sz MB] 旧项目记忆: $($_.Name)" -ForegroundColor Green
    }
}

# --- 回收站中的 Trae 缓存 ---
Write-Host "`n--- 清理 .obsolete 扩展残留 ---" -ForegroundColor Yellow
$obsoleteFile = "$traeHome\extensions\.obsolete"
if (Test-Path $obsoleteFile) {
    $obsolete = Get-Content $obsoleteFile -Raw | ConvertFrom-Json
    $obsoleteList = $obsolete.PSObject.Properties.Name
    foreach ($extId in $obsoleteList) {
        $extPath = "$traeHome\extensions\$extId"
        if (Test-Path $extPath) {
            $sz = [math]::Round((Get-ChildItem $extPath -Recurse -File | Measure-Object -Property Length -Sum).Sum / 1MB, 1)
            Remove-Item $extPath -Recurse -Force -ErrorAction SilentlyContinue
            $script:totalFreed += $sz
            Write-Host "[已清理 $sz MB] 废弃扩展: $extId" -ForegroundColor Green
        }
    }
}

# --- 结果汇总 ---
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "清理完成! 总计释放: $([math]::Round($totalFreed / 1024, 2)) GB ($totalFreed MB)" -ForegroundColor Green
Write-Host "完成时间: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" -ForegroundColor Gray
Write-Host "========================================`n" -ForegroundColor Cyan
Write-Host "提示: ModularData (AI模型缓存) 未清理，如需释放更多空间可手动删除:" -ForegroundColor Yellow
Write-Host "  $traeCN\ModularData (约 700 MB)" -ForegroundColor Gray
Write-Host "  $soloCN\ModularData (约 3.5 GB)" -ForegroundColor Gray
Write-Host "删除后首次使用 AI 功能时会重新下载。`n" -ForegroundColor Gray
