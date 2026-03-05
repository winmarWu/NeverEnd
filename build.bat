@echo off
chcp 65001 >nul
echo ========================================
echo   NeverEnd - 打包为 EXE
echo ========================================
echo.

if not exist "neverend.py" (
    echo [错误] 未找到 neverend.py
    pause
    exit /b 1
)

echo [1/2] 检查 PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 正在安装 PyInstaller...
    pip install pyinstaller
)

echo.
echo [2/2] 正在打包...
pyinstaller --noconfirm neverend.spec

if errorlevel 1 (
    echo.
    echo [失败] 打包过程中出现错误
    pause
    exit /b 1
)

echo.
echo ========================================
echo 完成！EXE 文件位于: dist\NeverEnd.exe
echo ========================================
pause
