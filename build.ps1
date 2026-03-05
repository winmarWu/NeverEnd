# NeverEnd - 打包为 EXE
$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  NeverEnd - 打包为 EXE" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

if (-not (Test-Path "neverend.py")) {
    Write-Host "[错误] 未找到 neverend.py" -ForegroundColor Red
    exit 1
}

Write-Host "[1/2] 检查 PyInstaller..." -ForegroundColor Yellow
try {
    pip show pyinstaller 2>$null | Out-Null
} catch {
    Write-Host "正在安装 PyInstaller..."
    pip install pyinstaller
}

Write-Host ""
Write-Host "[2/2] 正在打包..." -ForegroundColor Yellow
pyinstaller --noconfirm neverend.spec

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[失败] 打包过程中出现错误" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "完成！EXE 文件位于: dist\NeverEnd.exe" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
