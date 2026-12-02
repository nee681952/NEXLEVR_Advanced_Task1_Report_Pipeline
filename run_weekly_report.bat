
@echo off
cd /d "%~dp0"

echo Starting weekly sales report pipeline...

".venv\Scripts\python.exe" "scripts\weekly_report.py" >> "reports\pipeline_log.txt" 2>&1

if %errorlevel% equ 0 (
    echo Report generated successfully.
) else (
    echo Report generation failed. Check reports\pipeline_log.txt
)

pause
