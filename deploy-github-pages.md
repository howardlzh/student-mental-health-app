# GitHub Pages 部署指南

## 部署步骤

### 1. 创建GitHub仓库
1. 登录GitHub，创建新仓库
2. 仓库名：`student-mental-health-app`
3. 选择Public（公开）
4. 初始化README文件

### 2. 上传代码到GitHub
```bash
# 初始化Git（如果尚未初始化）
git init
git add .
git commit -m "初始提交：学生心理健康应用"

# 添加GitHub远程仓库
git remote add origin https://github.com/你的用户名/student-mental-health-app.git

# 推送代码
git branch -M main
git push -u origin main
```

### 3. 启用GitHub Pages
1. 进入仓库Settings → Pages
2. 选择部署源：GitHub Actions
3. 选择主题或自定义域名（可选）

### 4. 创建GitHub Actions工作流
创建 `.github/workflows/deploy.yml` 文件：
```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          
      - name: Install dependencies
        run: |
          cd client
          npm install
          
      - name: Build project
        run: |
          cd client
          npm run build
          
      - name: Deploy to GitHub Pages
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./client/dist
```

## 访问地址
部署成功后，您的应用将在以下地址访问：
`https://你的用户名.github.io/student-mental-health-app`

## 优势
- ✅ 完全免费
- ✅ 国内可访问（无需翻墙）
- ✅ 自动HTTPS
- ✅ 支持自定义域名
- ✅ 无需服务器配置

## 注意事项
1. 确保所有数据存储在localStorage（已配置）
2. 应用为纯前端，无需后端API
3. 支持离线使用
4. 数据仅在当前浏览器有效

## 自定义域名（可选）
如需自定义域名：
1. 在域名DNS添加CNAME记录指向GitHub Pages
2. 在仓库Settings → Pages中配置自定义域名
3. 启用强制HTTPS