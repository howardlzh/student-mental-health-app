#!/bin/bash
# Python后端启动脚本

echo "正在安装Python依赖..."
pip install -r requirements.txt

echo "启动Python后端服务器..."
uvicorn main:app --host 0.0.0.0 --port 3001 --reload