@echo off
chcp 936 >nul
title 打印参数程序

cd /d "%~dp0"

echo 正在启动程序...
python main.py
pause
