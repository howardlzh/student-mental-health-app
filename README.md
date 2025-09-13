# 学生心理支持小程序

一个专为学生设计的心理健康支持小程序，帮助记录情绪和提供心理自助工具。

## 功能特性

- 😊 **心情签到** - 选择表情和文字记录每日心情
- 🧰 **心理工具箱** - 包含呼吸练习、正念练习、压力贴士
- 📊 **情绪趋势** - 查看7天情绪变化记录
- 💬 **正向反馈** - 提交后获得随机鼓励语录

## 技术栈

### 前端
- Vue 3 + Vite
- 响应式设计，支持移动端
- 简洁友好的用户界面

### 后端
- Node.js + Express
- SQLite3 数据库
- RESTful API 设计

## 快速开始

### 安装依赖
```bash
npm run install-all
```

### 启动开发服务器
```bash
npm run dev
```

前端将在 `http://localhost:5173` 运行
后端将在 `http://localhost:3000` 运行

## API 接口

- `POST /mood/submit` - 提交心情记录
- `GET /mood/trend?user_id=xxx` - 获取情绪趋势
- `GET /feedback/random` - 获取随机反馈语录

## 数据库结构

### user_moods 表
- id: 主键
- user_id: 用户ID（匿名）
- date: 日期
- emotion: 情绪表情
- text: 心情文字
- created_at: 创建时间

### feedback_quotes 表
- id: 主键
- content: 反馈内容

## 部署说明

默认使用 SQLite3 数据库，可通过环境变量 `DB_PATH` 配置数据库路径。

支持部署到微信小程序和Web端，代码结构清晰，易于维护。

## 成功指标

- 70% 的学生完成首次心情签到
- 50% 的学生在签到后使用工具箱
- 平均练习时长 > 2 分钟