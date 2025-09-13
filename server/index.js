const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const sqlite3 = require('sqlite3').verbose();
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3001;

// 中间件
app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// 数据库初始化 - 在Vercel环境中使用临时目录
let dbPath;
if (process.env.VERCEL === '1') {
  // Vercel Serverless环境使用临时目录
  dbPath = path.join('/tmp', 'database.sqlite');
} else {
  dbPath = process.env.DB_PATH || path.join(__dirname, 'database.sqlite');
}
const db = new sqlite3.Database(dbPath);

// 创建表
db.serialize(() => {
  // 用户心情表
  db.run(`CREATE TABLE IF NOT EXISTS user_moods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    date TEXT NOT NULL,
    emotion TEXT NOT NULL,
    text TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
  )`);

  // 反馈语录表
  db.run(`CREATE TABLE IF NOT EXISTS feedback_quotes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL
  )`);

  // 插入默认反馈语录
  const defaultQuotes = [
    "今天也要对自己温柔一点哦 💙",
    "你已经做得很棒了，给自己一点鼓励吧 🌟",
    "每一个今天都是新的开始，加油！ ✨",
    "情绪就像天气，阴天过后总会放晴 ☀️",
    "照顾好自己是最重要的事 💪",
    "慢慢来，一切都会好起来的 🌈",
    "你的感受很重要，感谢你愿意表达出来 ❤️"
  ];

  db.get("SELECT COUNT(*) as count FROM feedback_quotes", (err, row) => {
    if (row.count === 0) {
      const stmt = db.prepare("INSERT INTO feedback_quotes (content) VALUES (?)");
      defaultQuotes.forEach(quote => stmt.run(quote));
      stmt.finalize();
    }
  });
});

// API路由

// 提交心情
app.post('/mood/submit', (req, res) => {
  const { user_id, emotion, text } = req.body;
  const date = new Date().toISOString().split('T')[0];

  db.run(
    "INSERT INTO user_moods (user_id, date, emotion, text) VALUES (?, ?, ?, ?)",
    [user_id, date, emotion, text],
    function(err) {
      if (err) {
        return res.status(500).json({ error: err.message });
      }
      res.json({ success: true, id: this.lastID });
    }
  );
});

// 情绪值映射表
const emotionValues = {
  '😀': 2,    // 开心
  '😐': 1,    // 平静  
  '😟': -1,   // 焦虑
  '😞': -1,   // 难过
  '😡': -2,   // 生气
  '😔': -2    // 孤独
};

// 获取情绪趋势（7天）- 返回完整7天数据
app.get('/mood/trend', (req, res) => {
  const { user_id } = req.query;
  const today = new Date();
  const sevenDaysAgo = new Date();
  sevenDaysAgo.setDate(today.getDate() - 6);
  
  // 生成完整的7天日期数组（从最新到最旧）
  const allDates = [];
  for (let i = 6; i >= 0; i--) {
    const date = new Date();
    date.setDate(today.getDate() - i);
    allDates.push(date.toISOString().split('T')[0]);
  }

  db.all(
    `SELECT date, emotion, text, created_at
     FROM user_moods 
     WHERE user_id = ? AND date >= ? 
     ORDER BY date DESC, created_at DESC`,
    [user_id, sevenDaysAgo.toISOString().split('T')[0]],
    (err, rows) => {
      if (err) {
        return res.status(500).json({ error: err.message });
      }
      
      // 按日期分组，包含所有详细记录和情绪统计
      const dailyRecords = {};
      rows.forEach(row => {
        if (!dailyRecords[row.date]) {
          dailyRecords[row.date] = {
            date: row.date,
            records: [],
            emotionCounts: {},
            totalScore: 0,
            mainEmotion: '',
            recordCount: 0
          };
        }
        dailyRecords[row.date].records.push({
          emotion: row.emotion,
          text: row.text,
          time: row.created_at
        });
        
        // 统计每种情绪的数量
        if (!dailyRecords[row.date].emotionCounts[row.emotion]) {
          dailyRecords[row.date].emotionCounts[row.emotion] = 0;
        }
        dailyRecords[row.date].emotionCounts[row.emotion]++;
      });

      // 计算每天的情绪总分和主要情绪
      Object.values(dailyRecords).forEach(day => {
        let mainEmotion = '😐';
        let maxCount = 0;
        day.totalScore = 0;
        
        // 计算总分和确定主要情绪
        Object.entries(day.emotionCounts).forEach(([emotion, count]) => {
          if (count > maxCount) {
            maxCount = count;
            mainEmotion = emotion;
          }
          day.totalScore += (emotionValues[emotion] || 0) * count;
        });
        
        day.mainEmotion = mainEmotion;
        day.averageScore = day.records.length > 0 
          ? parseFloat((day.totalScore / day.records.length).toFixed(1))
          : 0;
      });

      // 为所有7天日期创建完整数据（包括没有记录的日期）
      const completeResult = allDates.map(date => {
        if (dailyRecords[date]) {
          const day = dailyRecords[date];
          return {
            date: date,
            emotion: day.mainEmotion,
            count: day.records.length,
            totalScore: day.totalScore,
            averageScore: day.averageScore,
            records: day.records,
            emotionCounts: day.emotionCounts
          };
        } else {
          // 没有记录的日期
          return {
            date: date,
            emotion: '',
            count: 0,
            totalScore: 0,
            averageScore: 0,
            records: [],
            emotionCounts: {}
          };
        }
      });

      // 按日期倒序（最新在前）
      res.json(completeResult.reverse());
    }
  );
});

// 获取随机反馈
app.get('/feedback/random', (req, res) => {
  db.get(
    "SELECT content FROM feedback_quotes ORDER BY RANDOM() LIMIT 1",
    (err, row) => {
      if (err) {
        return res.status(500).json({ error: err.message });
      }
      res.json({ feedback: row ? row.content : "今天也要对自己温柔一点哦 💙" });
    }
  );
});

// 健康检查
app.get('/health', (req, res) => {
  res.json({ status: 'OK', timestamp: new Date().toISOString() });
});

// 仅在非Vercel环境下启动服务器
if (process.env.VERCEL !== '1') {
  app.listen(PORT, () => {
    console.log(`服务器运行在端口 ${PORT}`);
    console.log(`数据库路径: ${dbPath}`);
  });
}

module.exports = app;