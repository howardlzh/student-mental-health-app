# Python 后端服务

## 项目概述
这是学生心理健康应用的Python后端替代版本，完全兼容原有的Node.js后端API接口。

## 技术栈
- **框架**: FastAPI
- **数据库**: SQLite3
- **运行环境**: Python 3.13+
- **API文档**: 自动生成 (http://localhost:3001/docs)

## API接口
与Node.js后端完全兼容的接口：

### 1. 提交心情记录
- **方法**: POST
- **路径**: `/mood/submit`
- **参数**: 
  - `user_id`: 用户ID
  - `emotion`: 表情符号
  - `text`: 心情文字（可选）

### 2. 获取情绪趋势
- **方法**: GET  
- **路径**: `/mood/trend?user_id={user_id}`
- **返回**: 7天情绪数据（包含详细记录和统计）

### 3. 随机反馈语录
- **方法**: GET
- **路径**: `/feedback/random`
- **返回**: 随机鼓励语录

### 4. 健康检查
- **方法**: GET
- **路径**: `/health`
- **返回**: 服务状态信息

## 安装和运行

### 1. 安装依赖
```bash
pip install fastapi uvicorn
```

### 2. 启动服务
```bash
# 方式1: 使用启动脚本
python run.py

# 方式2: 直接运行
uvicorn main:app --host 0.0.0.0 --port 3001 --reload

# 方式3: 使用批处理文件 (Windows)
start.bat
```

### 3. 访问服务
- **API服务**: http://localhost:3001
- **交互文档**: http://localhost:3001/docs
- **健康检查**: http://localhost:3001/health

## 数据库结构
使用相同的SQLite数据库文件 `database.sqlite`，包含以下表：

### user_moods 表
- `id`: 主键
- `user_id`: 用户ID
- `date`: 日期
- `emotion`: 表情符号
- `text`: 心情文字
- `created_at`: 创建时间

### feedback_quotes 表
- `id`: 主键
- `content`: 反馈语录内容

## 情绪值映射
与Node.js后端完全一致的情绪值映射：
- `😀` = 2 (开心)
- `😐` = 1 (平静)  
- `😟` = -1 (焦虑)
- `😞` = -1 (难过)
- `😡` = -2 (生气)
- `😔` = -2 (孤独)

## 测试
```bash
# 运行功能测试
python simple_test.py

# 运行API接口测试  
python test_api.py
```

## 部署说明
1. 确保Python 3.13+环境
2. 安装依赖包
3. 复制原有的database.sqlite文件
4. 启动FastAPI服务
5. 前端无需任何修改，API接口完全兼容

## 优势
- 🚀 高性能FastAPI框架
- 📖 自动API文档
- 🔄 100% API兼容性
- 💾 相同数据库结构
- 🐍 Python生态优势