# Vercel 全栈部署指南

## 📋 部署前准备

### 1. 注册账号
- [Vercel](https://vercel.com) - 主部署平台
- [GitHub](https://github.com) - 代码托管（可选）

### 2. 安装必要工具
```bash
npm install -g vercel
```

## 🚀 部署步骤

### 步骤 1: 初始化项目
```bash
# 登录Vercel
vercel login

# 在项目根目录初始化
vercel
```

### 步骤 2: 配置环境变量
在Vercel控制台设置以下环境变量：
- `VITE_API_URL`: 您的Vercel部署域名（部署后自动生成）
- `NODE_ENV`: production

### 步骤 3: 部署到生产环境
```bash
vercel --prod
```

## 🔧 本地开发

### 启动开发服务器
```bash
# 安装依赖
npm run install-all

# 启动开发环境
npm run dev
```

### 环境变量配置
复制 `.env.example` 为 `.env`：
```bash
cp .env.example .env
```

## 🌐 访问应用

部署完成后，您将获得：
- 前端地址: `https://your-app.vercel.app`
- API地址: `https://your-app.vercel.app/api`

## 📊 数据库说明

当前使用SQLite本地数据库，在Vercel Serverless环境中：
- 数据库文件存储在 `/tmp` 目录
- 每次冷启动会重新初始化
- 建议生产环境使用Supabase或Railway PostgreSQL

## 🛠️ 故障排除

### 常见问题
1. **构建失败**: 检查Node.js版本兼容性
2. **API 404**: 确认vercel.json路由配置正确
3. **数据库错误**: 检查/tmp目录写入权限

### 查看日志
```bash
vercel logs
```

## 📈 后续优化建议

1. **数据库迁移**: 迁移到Supabase免费计划
2. **CDN配置**: 配置自定义域名和SSL
3. **监控**: 添加Vercel Analytics监控

## 📞 支持

如遇部署问题，请检查：
- Vercel文档: https://vercel.com/docs
- 项目README.md文件