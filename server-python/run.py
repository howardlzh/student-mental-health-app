#!/usr/bin/env python3
"""
Python后端启动脚本
直接运行此文件启动FastAPI服务
"""
import uvicorn
from main import app

if __name__ == "__main__":
    print("🚀 启动Python后端服务器...")
    print("📊 访问地址: http://localhost:3001")
    print("📖 API文档: http://localhost:3001/docs")
    print("⏹️  按 Ctrl+C 停止服务")
    print("-" * 50)
    
    uvicorn.run(app, host="0.0.0.0", port=3001)