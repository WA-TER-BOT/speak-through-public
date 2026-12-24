@echo off
setlocal
cd /d "%~dp0\.."

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  py -3 scripts\start.py %*
  goto :eof
)

where python >nul 2>nul
if %ERRORLEVEL%==0 (
  python scripts\start.py %*
  goto :eof
)

echo 未找到 Python。请先安装 Python 3.9 或更高版本，并确保 python 或 py 可用。
exit /b 1
