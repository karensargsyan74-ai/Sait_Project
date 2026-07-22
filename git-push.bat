@echo off
cd /d "%~dp0"
git add .
set /p msg="Сообщение коммита: "
if "%msg%"=="" (
  echo Сообщение пустое. Коммит отменён.
  pause
  exit /b 1
)
git commit -m "%msg%"
git push
pause
