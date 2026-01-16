@echo off
chcp 936 >nul
title 打印参数程序
echo 启动中...
cd /d "%~dp0"
python main.py
pause
