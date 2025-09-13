# 腾讯云云开发部署指南

## 部署前准备
1. 注册腾讯云账号并完成实名认证
2. 开通云开发服务（免费套餐）
3. 安装CloudBase CLI: npm install -g @cloudbase/cli

## 部署步骤
1. 登录: tcb login
2. 初始化: tcb init
3. 构建前端: cd client && npm run build
4. 部署前端: tcb hosting:deploy dist -e 环境ID
5. 部署后端: tcb functions:deploy -e 环境ID

## 访问地址
- 前端: https://环境ID.tcloudbaseapp.com
- API: https://环境ID.tcloudbaseapp.com/api

## 优势
- 国内服务器，访问速度快
- 免费额度和自动HTTPS
- 支持Node.js和Vue全栈部署