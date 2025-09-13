#!/bin/bash
echo "腾讯云云开发一键部署脚本"
echo "=========================="

# 安装 CloudBase CLI
echo "正在安装 CloudBase CLI..."
npm install -g @cloudbase/cli

echo "安装完成！请按以下步骤操作："
echo "1. 登录腾讯云: tcb login"
echo "2. 初始化项目: tcb init"
echo "3. 构建前端: cd client && npm run build"
echo "4. 部署前端: tcb hosting:deploy dist -e 你的环境ID"
echo "5. 部署后端: tcb functions:deploy -e 你的环境ID"

echo "部署完成后，你的应用将在 https://环境ID.tcloudbaseapp.com 可访问"