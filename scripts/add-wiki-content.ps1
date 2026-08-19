$filePath = "D:\Trae work\超级地球真理部\stats\mission-任务.json"
$content = Get-Content $filePath -Raw

$content = $content -replace '(        "wikiUrl": "https?://[^"]+")\s*(\})', '$1,
        "wikiContent": ""$2'

$content = $content -replace '(        "wikiUrl": "https?://[^"]+")\s*(,\s*"rewards":)', '$1,
        "wikiContent": "",
        $2'

$content = $content -replace '(        "wikiUrl": "https?://[^"]+")\s*(,\s*"difficulty":)', '$1,
        "wikiContent": "",
        $2'

Set-Content $filePath $content -NoNewline

Write-Host "✅ 已为所有任务添加wikiContent字段"
