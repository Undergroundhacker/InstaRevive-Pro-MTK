@echo off
echo Installing dependencies...
pip install -r requirements.txt -q

echo Building EXE...
pyinstaller --onefile --windowed --icon=assets/icon.ico --name=InstaRevive-Pro.exe main.py

echo Build Complete!
if exist dist\InstaRevive-Pro.exe (
    echo [+] SUCCESS: dist\InstaRevive-Pro.exe
) else (
    echo [!] FAILED: EXE not created!
)

pause
