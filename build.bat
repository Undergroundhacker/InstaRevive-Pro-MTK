@echo off
echo Building EXE...
pyinstaller --onefile --windowed --name=InstaRevive-Pro 1-app.py

echo Build Complete!
if exist dist\InstaRevive-Pro.exe (
    echo [+] SUCCESS: dist\InstaRevive-Pro.exe
) else (
    echo [!] FAILED: EXE not created!
    exit /b 1
)
