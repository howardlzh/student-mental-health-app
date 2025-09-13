from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os
from pathlib import Path
from typing import List, Optional, Dict, Any
import random
from datetime import datetime, timedelta
import uvicorn

# 创建FastAPI应用
app = FastAPI(title="学生心理健康后端", version="1.0.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # Vue开发服务器端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据库配置
DB_PATH = os.getenv("DB_PATH", "database.sqlite")

# 情绪值映射表（与Node.js保持一致）
EMOTION_VALUES = {
    '😀': 2,    # 开心
    '😐': 1,    # 平静  
    '😟': -1,   # 焦虑
    '😞': -1,   # 难过
    '😡': -2,   # 生气
    '😔': -2    # 孤独
}

def init_database():
    """初始化数据库，创建表和默认数据"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # 创建用户心情表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_moods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            date TEXT NOT NULL,
            emotion TEXT NOT NULL,
            text TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # 创建反馈语录表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback_quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    
    # 插入默认反馈语录（如果表为空）
    cursor.execute("SELECT COUNT(*) FROM feedback_quotes")
    if cursor.fetchone()[0] == 0:
        default_quotes = [
            "今天也要对自己温柔一点哦 💙",
            "你已经做得很棒了，给自己一点鼓励吧 🌟",
            "每一个今天都是新的开始，加油！ ✨",
            "情绪就像天气，阴天过后总会放晴 ☀️",
            "照顾好自己是最重要的事 💪",
            "慢慢来，一切都会好起来的 🌈",
            "你的感受很重要，感谢你愿意表达出来 ❤️"
        ]
        for quote in default_quotes:
            cursor.execute("INSERT INTO feedback_quotes (content) VALUES (?)", (quote,))
    
    conn.commit()
    conn.close()

@app.on_event("startup")
async def startup_event():
    """应用启动时初始化数据库"""
    init_database()
    print(f"数据库已初始化，路径: {DB_PATH}")

@app.post("/mood/submit")
async def submit_mood(user_id: str, emotion: str, text: Optional[str] = None):
    """
    提交心情记录
    参数格式与Node.js保持一致
    """
    try:
        date = datetime.now().strftime("%Y-%m-%d")
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO user_moods (user_id, date, emotion, text) VALUES (?, ?, ?, ?)",
            (user_id, date, emotion, text)
        )
        
        conn.commit()
        mood_id = cursor.lastrowid
        conn.close()
        
        return {"success": True, "id": mood_id}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"提交心情失败: {str(e)}")

@app.get("/mood/trend")
async def get_mood_trend(user_id: str):
    """
    获取7天情绪趋势数据
    返回格式与Node.js完全一致
    """
    try:
        # 生成完整的7天日期数组（从最新到最旧）
        today = datetime.now()
        all_dates = []
        for i in range(6, -1, -1):  # 从6天前到今天
            date = today - timedelta(days=i)
            all_dates.append(date.strftime("%Y-%m-%d"))
        
        # 查询数据库
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row  # 允许以字典方式访问行
        cursor = conn.cursor()
        
        seven_days_ago = (today - timedelta(days=6)).strftime("%Y-%m-%d")
        
        cursor.execute("""
            SELECT date, emotion, text, created_at
            FROM user_moods 
            WHERE user_id = ? AND date >= ?
            ORDER BY date DESC, created_at DESC
        """, (user_id, seven_days_ago))
        
        rows = cursor.fetchall()
        conn.close()
        
        # 按日期分组处理数据
        daily_records = {}
        for row in rows:
            date = row["date"]
            if date not in daily_records:
                daily_records[date] = {
                    "date": date,
                    "records": [],
                    "emotionCounts": {},
                    "totalScore": 0,
                    "mainEmotion": '',
                    "recordCount": 0
                }
            
            # 添加记录
            daily_records[date]["records"].append({
                "emotion": row["emotion"],
                "text": row["text"],
                "time": row["created_at"]
            })
            
            # 统计情绪数量
            emotion = row["emotion"]
            if emotion not in daily_records[date]["emotionCounts"]:
                daily_records[date]["emotionCounts"][emotion] = 0
            daily_records[date]["emotionCounts"][emotion] += 1
        
        # 计算每天的情绪总分和主要情绪
        for date, day_data in daily_records.items():
            main_emotion = '😐'
            max_count = 0
            day_data["totalScore"] = 0
            
            # 计算总分和确定主要情绪
            for emotion, count in day_data["emotionCounts"].items():
                if count > max_count:
                    max_count = count
                    main_emotion = emotion
                day_data["totalScore"] += (EMOTION_VALUES.get(emotion, 0) * count)
            
            day_data["mainEmotion"] = main_emotion
            record_count = len(day_data["records"])
            day_data["averageScore"] = round(day_data["totalScore"] / record_count, 1) if record_count > 0 else 0
        
        # 为所有7天日期创建完整数据（包括没有记录的日期）
        complete_result = []
        for date in all_dates:
            if date in daily_records:
                day = daily_records[date]
                complete_result.append({
                    "date": date,
                    "emotion": day["mainEmotion"],
                    "count": len(day["records"]),
                    "totalScore": day["totalScore"],
                    "averageScore": day["averageScore"],
                    "records": day["records"],
                    "emotionCounts": day["emotionCounts"]
                })
            else:
                # 没有记录的日期
                complete_result.append({
                    "date": date,
                    "emotion": "",
                    "count": 0,
                    "totalScore": 0,
                    "averageScore": 0,
                    "records": [],
                    "emotionCounts": {}
                })
        
        # 按日期倒序（最新在前）与Node.js保持一致
        complete_result.reverse()
        return complete_result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取情绪趋势失败: {str(e)}")

@app.get("/feedback/random")
async def get_random_feedback():
    """获取随机反馈语录"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("SELECT content FROM feedback_quotes ORDER BY RANDOM() LIMIT 1")
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {"feedback": row[0]}
        else:
            return {"feedback": "今天也要对自己温柔一点哦 💙"}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取反馈语录失败: {str(e)}")

@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {
        "status": "OK", 
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3001)