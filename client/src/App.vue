
<template>
  <div class="app">
    <div v-if="currentPage === 'home'" class="page">
      <div class="card">
        <h2>今天的心情如何？</h2>
        <div class="emotions">
          <button 
            v-for="emotion in emotions" 
            :key="emotion.emoji"
            :class="{ selected: selectedEmotion === emotion.emoji }"
            @click="selectEmotion(emotion.emoji)"
            class="emotion-btn"
          >
            {{ emotion.emoji }} {{ emotion.label }}
          </button>
        </div>
        <textarea 
          v-model="moodText" 
          placeholder="想说点什么吗？"
          class="text-input"
        ></textarea>
        <button @click="submitMood" :disabled="!selectedEmotion" class="submit-btn">
          提交
        </button>
      </div>
    </div>

    <div v-if="currentPage === 'toolbox'" class="page">
      <div class="card">
        <h2>心理工具箱</h2>
        <div class="tools">
          <div v-for="tool in tools" :key="tool.id" class="tool-card" @click="startTool(tool.id)">
            <h3>{{ tool.title }}</h3>
            <p>{{ tool.description }}</p>
          </div>
        </div>
      </div>
    </div>

    <div v-if="currentPage === 'profile'" class="page">
      <div class="card">
        <h2>我的心情</h2>
        <div class="trend-chart">
          <p v-if="moodTrend.length === 0">暂无数据，先去记录心情吧！</p>
          <div v-else class="chart-container">
            <div class="chart">
              <div 
                v-for="(mood, index) in processedTrendData" 
                :key="index" 
                class="chart-bar"
                :style="{ height: getBarHeight(Math.abs(mood.totalScore)) + 'px' }"
                :class="getBarClassByScore(mood.totalScore)"
                @click="showTooltip(mood, $event)"
              >
                <span class="bar-label">{{ mood.emotion }}</span>
                <span class="bar-count">{{ mood.totalScore }}</span>
                <span class="bar-date">{{ formatChartDate(mood.date) }}</span>
              </div>
            </div>
            <div class="modal-overlay" v-if="tooltipVisible" @click.self="hideTooltip">
              <div class="modal emotion-detail-modal">
                <h3>{{ formatDate(tooltipData.date) }} 情绪详情</h3>
                <div class="emotion-score">
                  <div class="score-label">总体评分:</div>
                  <div class="score-value" :class="getScoreClass(tooltipData.totalScore)">
                    {{ tooltipData.totalScore > 0 ? '+' : '' }}{{ tooltipData.totalScore }}
                  </div>
                </div>
                <div class="tooltip-records">
                  <div v-for="(record, idx) in tooltipData.records" :key="idx" class="tooltip-record">
                    <span class="record-emoji">{{ record.emotion }}</span>
                    <span class="record-text">{{ record.text || '无文字记录' }}</span>
                    <span class="record-time">{{ formatTime(record.timestamp) }}</span>
                  </div>
                </div>
                <button @click="hideTooltip" class="btn-secondary">关闭</button>
              </div>
            </div>
            <div class="chart-legend">
              <div class="legend-item" v-for="emotion in emotions" :key="emotion.emoji">
                <span class="legend-emoji">{{ emotion.emoji }}</span>
                <span class="legend-label">{{ emotion.label }} ({{ emotion.value > 0 ? '+' : '' }}{{ emotion.value }})</span>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 日历部分 -->
        <div class="calendar-container">
          <div class="calendar-header">
            <button @click="prevMonth" class="calendar-nav-btn"><</button>
            <h3>{{ currentMonthYear }}</h3>
            <button @click="nextMonth" class="calendar-nav-btn">></button>
          </div>
          <div class="calendar-weekdays">
            <div v-for="day in weekdays" :key="day" class="weekday">{{ day }}</div>
          </div>
          <div class="calendar-days">
            <div 
              v-for="day in calendarDays" 
              :key="day.date" 
              class="calendar-day" 
              :class="{ 
                'other-month': !day.currentMonth, 
                'has-mood': day.hasMood,
                'selected-day': isSelectedDay(day.date)
              }"
              @click="selectDay(day)"
            >
              <span class="day-number">{{ new Date(day.date).getDate() }}</span>
              <span v-if="day.hasMood" class="mood-indicator" :class="getMoodClass(day.dominantMood)">
                {{ day.dominantMood }}
              </span>
            </div>
          </div>
        </div>
        
        <!-- 选中日期的详情 -->
        <div v-if="selectedDayData" class="selected-day-details">
          <h3>{{ formatDate(selectedDayData.date) }} 情绪记录</h3>
          <div class="emotion-score" v-if="selectedDayData.totalScore !== undefined">
            <div class="score-label">总体评分:</div>
            <div class="score-value" :class="getScoreClass(selectedDayData.totalScore)">
              {{ selectedDayData.totalScore > 0 ? '+' : '' }}{{ selectedDayData.totalScore }}
            </div>
          </div>
          <div class="day-records" v-if="selectedDayData.records && selectedDayData.records.length > 0">
            <div v-for="(record, idx) in selectedDayData.records" :key="idx" class="day-record">
              <span class="record-emoji">{{ record.emotion }}</span>
              <span class="record-text">{{ record.text || '无文字记录' }}</span>
              <span class="record-time">{{ formatTime(record.timestamp) }}</span>
            </div>
          </div>
          <div v-else class="no-records">
            当天没有情绪记录
          </div>
        </div>
      </div>
    </div>

    <div v-if="showFeedback" class="modal-overlay">
      <div class="modal">
        <h3>{{ feedbackMessage }}</h3>
        <div class="modal-buttons">
          <button @click="goToToolbox" class="btn-primary">去工具箱看看</button>
          <button @click="closeFeedback" class="btn-secondary">返回首页</button>
        </div>
      </div>
    </div>

    <div v-if="showBreathingExercise" class="modal-overlay">
      <div class="modal breathing-modal">
        <button @click="closeBreathingExercise" class="close-btn">×</button>
        <BreathingExercise />
      </div>
    </div>

    <div v-if="showMindfulnessExercise" class="modal-overlay">
      <div class="modal mindfulness-modal">
        <button @click="closeMindfulnessExercise" class="close-btn">×</button>
        <MindfulnessExercise @close="closeMindfulnessExercise" />
      </div>
    </div>

    <div v-if="showTips" class="modal-overlay">
      <div class="modal tips-modal">
        <button @click="closeTips" class="modal-close-btn">×</button>
        <StudyTips @close="closeTips" />
      </div>
    </div>

    <div v-if="showDecompressionZone" class="modal-overlay">
      <div class="modal decompression-modal">
        <button @click="closeDecompressionZone" class="modal-close-btn">×</button>
        <DecompressionZone :close="closeDecompressionZone" @open-snake-game="openSnakeGame" />
      </div>
    </div>

    <div v-if="showSnakeGame" class="modal-overlay">
      <div class="modal snake-game-modal">
        <SnakeGame :close="closeSnakeGame" />
      </div>
    </div>

    <nav class="bottom-nav">
      <button 
        :class="{ active: currentPage === 'home' }" 
        @click="currentPage = 'home'"
      >
        🏠 首页
      </button>
      <button 
        :class="{ active: currentPage === 'toolbox' }" 
        @click="currentPage = 'toolbox'"
      >
        🧰 工具箱
      </button>
      <button 
        :class="{ active: currentPage === 'profile' }" 
        @click="loadMoodTrend"
      >
        👤 我的
      </button>
    </nav>
  </div>
</template>

<script>
import BreathingExercise from './components/BreathingExercise.vue';
import MindfulnessExercise from './components/MindfulnessExercise.vue';
import StudyTips from './components/StudyTips.vue';
import DecompressionZone from './components/DecompressionZone.vue';
import SnakeGame from './components/SnakeGame.vue';

// 前端存储版本 - 无需后端API

export default {
  name: 'App',
  components: {
    BreathingExercise,
    MindfulnessExercise,
    StudyTips,
    DecompressionZone,
    SnakeGame
  },
  data() {
    return {
      currentPage: 'home',
      currentTool: null,
      selectedEmotion: null,
      moodText: '',
      showFeedback: false,
      feedbackMessage: '',
      moodTrend: [],
      tooltipVisible: false,
      tooltipData: null,
      tooltipX: 0,
      tooltipY: 0,
      // 日历相关数据
      currentMonth: new Date().getMonth(),
      currentYear: new Date().getFullYear(),
      weekdays: ['日', '一', '二', '三', '四', '五', '六'],
      selectedDayData: null,
      calendarMoodData: {}, // 存储日期和情绪数据的映射
      emotions: [
        { emoji: '😀', label: '开心', value: 2 },
        { emoji: '😐', label: '平静', value: 1 },
        { emoji: '😟', label: '焦虑', value: -1 },
        { emoji: '😞', label: '难过', value: -1 },
        { emoji: '😡', label: '生气', value: -2 },
        { emoji: '😔', label: '孤独', value: -2 }
      ],
      tools: [
        { id: 'breathing', title: '呼吸练习', description: '3分钟动画引导' },
        { id: 'mindfulness', title: '正念小练习', description: '2分钟音频+文本' },
        { id: 'tips', title: '学习压力贴士', description: '简短文字' },
        { id: 'decompression', title: '解压专区', description: '小游戏、音乐、笑话' }
      ],
      showBreathingExercise: false,
      showMindfulnessExercise: false,
      showTips: false,
      showDecompressionZone: false,
      showSnakeGame: false
    };
  },
  computed: {
    processedTrendData() {
      // 假设moodTrend已经是按日期排序的7天完整数据
      return this.moodTrend.map(day => {
        return {
          date: day.date,
          emotion: day.dominantEmotion || '😐', // 使用主要情绪或默认平静
          count: day.totalScore || 0, // 使用总评分
          records: day.records || [], // 当天的所有情绪记录
          totalScore: day.totalScore || 0, // 总评分
          averageScore: day.averageScore || 0 // 平均评分
        };
      });
    },
    currentMonthYear() {
      const months = ['一月', '二月', '三月', '四月', '五月', '六月', '七月', '八月', '九月', '十月', '十一月', '十二月'];
      return `${months[this.currentMonth]} ${this.currentYear}`;
    },
    calendarDays() {
      const days = [];
      
      // 获取当月第一天
      const firstDay = new Date(this.currentYear, this.currentMonth, 1);
      // 获取当月最后一天
      const lastDay = new Date(this.currentYear, this.currentMonth + 1, 0);
      
      // 获取当月第一天是星期几（0-6，0表示星期日）
      const firstDayOfWeek = firstDay.getDay();
      
      // 添加上个月的日期
      const prevMonthLastDay = new Date(this.currentYear, this.currentMonth, 0).getDate();
      for (let i = firstDayOfWeek - 1; i >= 0; i--) {
        const date = new Date(this.currentYear, this.currentMonth - 1, prevMonthLastDay - i);
        const dateStr = this.formatDateForKey(date);
        days.push({
          date: dateStr,
          currentMonth: false,
          hasMood: this.calendarMoodData[dateStr] ? true : false,
          dominantMood: this.calendarMoodData[dateStr]?.dominantEmotion || null
        });
      }
      
      // 添加当月的日期
      for (let i = 1; i <= lastDay.getDate(); i++) {
        const date = new Date(this.currentYear, this.currentMonth, i);
        const dateStr = this.formatDateForKey(date);
        days.push({
          date: dateStr,
          currentMonth: true,
          hasMood: this.calendarMoodData[dateStr] ? true : false,
          dominantMood: this.calendarMoodData[dateStr]?.dominantEmotion || null
        });
      }
      
      // 添加下个月的日期，补齐6行7列
      const daysNeeded = 42 - days.length;
      for (let i = 1; i <= daysNeeded; i++) {
        const date = new Date(this.currentYear, this.currentMonth + 1, i);
        const dateStr = this.formatDateForKey(date);
        days.push({
          date: dateStr,
          currentMonth: false,
          hasMood: this.calendarMoodData[dateStr] ? true : false,
          dominantMood: this.calendarMoodData[dateStr]?.dominantEmotion || null
        });
      }
      
      return days;
    }
  },
  methods: {
    selectEmotion(emoji) {
      this.selectedEmotion = emoji;
    },
    async submitMood() {
      try {
        const userId = this.getUserId();
        const today = new Date().toISOString().split('T')[0];
        
        // 保存到localStorage
        const moodData = {
          user_id: userId,
          date: today,
          emotion: this.selectedEmotion,
          text: this.moodText,
          timestamp: new Date().toISOString()
        };
        
        // 获取现有数据或初始化
        const existingData = JSON.parse(localStorage.getItem('mood_records') || '[]');
        existingData.push(moodData);
        localStorage.setItem('mood_records', JSON.stringify(existingData));
        
        // 显示随机反馈
        const feedbackQuotes = [
          "今天也要对自己温柔一点哦 💙",
          "你已经做得很棒了，给自己一点鼓励吧 🌟",
          "每一个今天都是新的开始，加油！ ✨",
          "情绪就像天气，阴天过后总会放晴 ☀️",
          "照顾好自己是最重要的事 💪",
          "慢慢来，一切都会好起来的 🌈"
        ];
        this.feedbackMessage = feedbackQuotes[Math.floor(Math.random() * feedbackQuotes.length)];
        this.showFeedback = true;
        
        this.selectedEmotion = null;
        this.moodText = '';
      } catch (error) {
        console.error('提交心情失败:', error);
        alert('提交失败，请重试');
      }
    },
    async loadMoodTrend() {
      try {
        // 从localStorage加载数据
        const moodRecords = JSON.parse(localStorage.getItem('mood_records') || '[]');
        
        // 处理情绪趋势数据
        const emotionValues = {
          "😀": 2, "😐": 1, "😟": -1, "😞": -1, "😡": -2, "😔": -2
        };
        
        // 按日期分组并计算分数
        const trendByDate = {};
        moodRecords.forEach(record => {
          if (!trendByDate[record.date]) {
            trendByDate[record.date] = {
              date: record.date,
              totalScore: 0,
              records: []
            };
          }
          const score = emotionValues[record.emotion] || 0;
          trendByDate[record.date].totalScore += score;
          trendByDate[record.date].records.push({
            emotion: record.emotion,
            text: record.text,
            timestamp: record.timestamp
          });
        });
        
        this.moodTrend = Object.values(trendByDate);
        
        // 处理日历数据
        this.processCalendarData(this.moodTrend);
        
        this.currentPage = 'profile';
      } catch (error) {
        console.error('加载情绪趋势失败:', error);
        this.moodTrend = [];
        this.currentPage = 'profile';
      }
    },
    processCalendarData(data) {
      // 重置日历数据
      this.calendarMoodData = {};
      
      // 处理每一天的数据
      data.forEach(day => {
        if (day.date) {
          const dateKey = this.formatDateForKey(new Date(day.date));
          this.calendarMoodData[dateKey] = {
            dominantEmotion: day.dominantEmotion || '😐',
            totalScore: day.totalScore || 0,
            records: day.records || [],
            date: day.date
          };
        }
      });
    },
    formatDateForKey(date) {
      // 格式化日期为 YYYY-MM-DD 形式，用作对象键
      return date instanceof Date 
        ? `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
        : date;
    },
    prevMonth() {
      if (this.currentMonth === 0) {
        this.currentMonth = 11;
        this.currentYear--;
      } else {
        this.currentMonth--;
      }
    },
    nextMonth() {
      if (this.currentMonth === 11) {
        this.currentMonth = 0;
        this.currentYear++;
      } else {
        this.currentMonth++;
      }
    },
    selectDay(day) {
      const dateKey = day.date;
      if (this.calendarMoodData[dateKey]) {
        this.selectedDayData = this.calendarMoodData[dateKey];
      } else {
        // 如果没有数据，创建一个空的数据结构
        this.selectedDayData = {
          date: dateKey,
          records: [],
          totalScore: 0
        };
      }
    },
    isSelectedDay(date) {
      return this.selectedDayData && this.formatDateForKey(new Date(this.selectedDayData.date)) === this.formatDateForKey(new Date(date));
    },
    getMoodClass(emoji) {
      if (!emoji) return '';
      const emotion = this.emotions.find(e => e.emoji === emoji);
      if (!emotion) return '';
      return emotion.value > 0 ? 'positive-mood' : emotion.value < 0 ? 'negative-mood' : 'neutral-mood';
    },
    async startTool(toolId) {
      if (toolId === 'breathing') {
        // 在当前页面显示呼吸练习
        this.showBreathingExercise = true;
      } else if (toolId === 'mindfulness') {
        // 显示正念小练习
        this.showMindfulnessExercise = true;
      } else if (toolId === 'tips') {
        // 显示学习压力贴士
        this.showTips = true;
        this.showRandomTip();
      } else if (toolId === 'decompression') {
        // 显示解压专区
        this.showDecompressionZone = true;
      } else {
        alert(`开始${this.tools.find(t => t.id === toolId).title}`);
      }
    },
    
    closeDecompressionZone() {
      this.showDecompressionZone = false;
    },
    
    openSnakeGame() {
      this.showSnakeGame = true;
      this.showDecompressionZone = false;
    },
    
    closeSnakeGame() {
      this.showSnakeGame = false;
    },
    goBack() {
      this.$router.go(-1);
    },
    goToToolbox() {
      this.showFeedback = false;
      this.currentPage = 'toolbox';
    },
    closeFeedback() {
      this.showFeedback = false;
      this.currentPage = 'home';
    },
    closeBreathingExercise() {
      this.showBreathingExercise = false;
    },
    closeMindfulnessExercise() {
      this.showMindfulnessExercise = false;
    },
    closeTips() {
      this.showTips = false;
    },
    getUserId() {
      let userId = localStorage.getItem('user_id');
      if (!userId) {
        userId = 'user_' + Math.random().toString(36).substr(2, 9);
        localStorage.setItem('user_id', userId);
      }
      return userId;
    },
    formatDate(dateStr) {
      return new Date(dateStr).toLocaleDateString('zh-CN');
    },
    formatChartDate(dateStr) {
      const date = new Date(dateStr);
      return `${date.getMonth() + 1}/${date.getDate()}`;
    },
    getBarHeight(count) {
      return Math.min(count * 30 + 40, 200); // 最大高度200px
    },
    getBarClass(emotion) {
      const emotionObj = this.emotions.find(e => e.emoji === emotion);
      if (!emotionObj) return 'neutral';
      return emotionObj.value > 0 ? 'positive' : emotionObj.value < 0 ? 'negative' : 'neutral';
    },
    getBarClassByScore(score) {
      return score > 0 ? 'positive' : score < 0 ? 'negative' : 'neutral';
    },
    getScoreClass(score) {
      return score > 0 ? 'positive-text' : score < 0 ? 'negative-text' : 'neutral-text';
    },
    showTooltip(moodData, event) {
      // 显示详细的情绪记录和总评分
      this.tooltipData = {
        date: moodData.date,
        records: moodData.records || [],
        totalScore: moodData.totalScore || 0,
        averageScore: moodData.averageScore || 0
      };
      this.tooltipVisible = true;
      this.tooltipX = event.clientX + 10;
      this.tooltipY = event.clientY + 10;
    },
    hideTooltip() {
      this.tooltipVisible = false;
      this.tooltipData = null;
    },
    formatTime(timeStr) {
      const date = new Date(timeStr);
      return date.toLocaleTimeString('zh-CN', { 
        hour: '2-digit', 
        minute: '2-digit' 
      });
    }
  }
};
</script>

<style>
* {
  box-sizing: border-box;
}

.app {
  min-height: 100vh;
  padding-bottom: 60px;
}

.page {
  padding: 20px;
}

.card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}

h2 {
  text-align: center;
  margin: 0 0 20px 0;
  color: #333;
}

.emotions {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  margin-bottom: 20px;
}

.emotion-btn {
  padding: 12px;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  background: white;
  font-size: 16px;
  cursor: pointer;
  transition: all 0.2s;
}

.emotion-btn:hover {
  border-color: #667eea;
}

.emotion-btn.selected {
  border-color: #667eea;
  background: #667eea;
  color: white;
}

.text-input {
  width: 100%;
  min-height: 80px;
  padding: 12px;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  font-size: 14px;
  resize: vertical;
  margin-bottom: 20px;
}

.submit-btn {
  width: 100%;
  padding: 14px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 16px;
  cursor: pointer;
}

.submit-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.tools {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.tool-card {
  padding: 16px;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s;
}

.tool-card:hover {
  border-color: #667eea;
  background: #f8f9ff;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal {
  background: white;
  padding: 24px;
  border-radius: 16px;
  text-align: center;
  max-width: 300px;
  width: 90%;
}

.modal h3 {
  margin: 0 0 20px 0;
  color: #333;
}

.modal-buttons {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.btn-primary {
  padding: 12px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.btn-secondary {
  padding: 12px;
  background: #f0f0f0;
  color: #666;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.bottom-nav {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: white;
  display: flex;
  padding: 10px;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.1);
}

.bottom-nav button {
  flex: 1;
  padding: 12px;
  border: none;
  background: none;
  cursor: pointer;
  font-size: 14px;
}

.bottom-nav button.active {
  color: #667eea;
  font-weight: bold;
}

.trend-items {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.trend-item {
  display: flex;
  justify-content: space-between;
  padding: 8px;
  border-bottom: 1px solid #f0f0f0;
}

.date {
  color: #666;
}

.emotion {
  font-size: 18px;
}

.chart-container {
  margin-top: 20px;
}

.chart {
  display: flex;
  align-items: flex-end;
  justify-content: space-around;
  height: 200px;
  padding: 20px 0;
  border-bottom: 2px solid #e0e0e0;
}

.chart-bar {
  width: 40px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-end;
  transition: all 0.3s ease;
  position: relative;
}

.chart-bar.positive {
  background: linear-gradient(to top, #4CAF50, #8BC34A);
}

.chart-bar.negative {
  background: linear-gradient(to top, #F44336, #FF9800);
}

.chart-bar.neutral {
  background: linear-gradient(to top, #2196F3, #03A9F4);
}

.bar-label {
  font-size: 20px;
  margin-bottom: 5px;
}

.bar-date {
  font-size: 12px;
  color: #666;
  margin-top: 5px;
}

.chart-legend {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  margin-top: 20px;
  padding: 15px;
  background: #f8f9fa;
  border-radius: 8px;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.legend-emoji {
  font-size: 16px;
}

.legend-label {
  font-size: 12px;
  color: #666;
}

.bar-count {
  font-size: 14px;
  font-weight: bold;
  color: white;
  margin: 5px 0;
}

.chart-tooltip {
  position: fixed;
  background: white;
  border: 2px solid #667eea;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  z-index: 1000;
  max-width: 300px;
  max-height: 400px;
  overflow-y: auto;
}

.tooltip-date {
  font-weight: bold;
  color: #333;
  margin-bottom: 12px;
  border-bottom: 2px solid #f0f0f0;
  padding-bottom: 8px;
}

.tooltip-records {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.tooltip-record {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px;
  border-radius: 6px;
  background: #f8f9ff;
}

.record-emoji {
  font-size: 18px;
  min-width: 24px;
}

.record-text {
  flex: 1;
  font-size: 14px;
  color: #333;
}

.record-time {
  font-size: 12px;
  color: #666;
  white-space: nowrap;
}

.emotion-detail-modal {
  width: 90%;
  max-width: 350px;
  max-height: 80vh;
  overflow-y: auto;
}

.emotion-score {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 15px;
  padding: 10px;
  background: #f8f9ff;
  border-radius: 8px;
}

.score-label {
  font-weight: bold;
  margin-right: 10px;
}

.score-value {
  font-size: 18px;
  font-weight: bold;
}

.positive-text {
  color: #4CAF50;
}

.negative-text {
  color: #F44336;
}

.neutral-text {
  color: #2196F3;
}

/* 日历样式 */
.calendar-container {
  margin: 20px 0;
  width: 320px; /* 增加宽度以适应更大的间隔 */
  padding: 15px;
  margin-left: 0; /* 移除负边距 */
  transform: scale(0.9); /* 整体缩小0.9倍 */
  transform-origin: left top; /* 从左上角开始缩放 */
}





.calendar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.calendar-nav-btn {
  background: #f0f0f0;
  border: none;
  border-radius: 50%;
  width: 30px;
  height: 30px;
  font-size: 16px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.calendar-nav-btn:hover {
  background: #e0e0e0;
}

.calendar-weekdays {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  text-align: center;
  font-weight: bold;
  margin-bottom: 15px;
  gap: 20px; /* 增加星期之间的间隔 */
  margin-left: -30px; /* 日期整体再向左移动1厘米 */
}

.weekday {
  padding: 8px;
  color: #666;
  font-size: 14px;
}

.calendar-days {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8px;
  grid-auto-rows: 45px; /* 增加行高 */
  margin-left: -30px; /* 日期整体再向左移动1厘米 */
}

.calendar-day {
  aspect-ratio: 1;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  position: relative;
  padding: 5px;
  width: 100%;
  height: 40px; /* 固定高度 */
}

.calendar-day:hover {
  background: #f8f9ff;
  border-color: #667eea;
}

.calendar-day.other-month {
  color: #ccc;
  background: #f9f9f9;
}

.calendar-day.has-mood {
  border-color: #667eea;
}

.calendar-day.selected-day {
  background: #e8f0fe;
  border-color: #4285f4;
  box-shadow: 0 0 0 2px rgba(66, 133, 244, 0.3);
}

.day-number {
  font-size: 12px;
  margin-bottom: 1px;
}

.mood-indicator {
  font-size: 14px;
}

.positive-mood {
  color: #4CAF50;
}

.negative-mood {
  color: #F44336;
}

.neutral-mood {
  color: #2196F3;
}

.selected-day-details {
  margin-top: 20px;
  padding: 15px;
  background: #f8f9ff;
  border-radius: 12px;
  border: 1px solid #e0e0e0;
}

.day-records {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-top: 15px;
}

.day-record {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.no-records {
  text-align: center;
  color: #666;
  padding: 20px;
}

.breathing-modal {
  width: 90%;
  max-width: 400px;
  max-height: 80vh;
  overflow: hidden;
  position: relative;
}

.modal-close-btn {
  position: absolute;
  top: 10px;
  right: 10px;
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  z-index: 1001;
  color: #666;
}

.modal-close-btn:hover {
  color: #333;
}

.mindfulness-modal {
  width: 90%;
  max-width: 450px;
  max-height: 80vh;
  overflow-y: auto;
}

.mindfulness-content {
  padding: 20px;
}

.audio-player {
  margin: 20px 0;
  padding: 15px;
  background: #f8f9ff;
  border-radius: 12px;
  text-align: center;
}

.audio-controls {
  display: flex;
  gap: 10px;
  justify-content: center;
  margin-top: 15px;
}

.play-btn, .pause-btn {
  padding: 10px 20px;
  border: 2px solid #667eea;
  border-radius: 8px;
  background: white;
  color: #667eea;
  cursor: pointer;
  font-size: 14px;
}

.play-btn:hover, .pause-btn:hover {
  background: #667eea;
  color: white;
}

.mindfulness-text {
  margin-top: 20px;
  padding: 15px;
  background: #f0f8ff;
  border-radius: 12px;
}

.mindfulness-text h4 {
  margin: 0 0 15px 0;
  color: #2c5282;
}

.mindfulness-text ol {
  margin: 0;
  padding-left: 20px;
}

.mindfulness-text li {
  margin-bottom: 8px;
  color: #4a5568;
}

.tips-modal {
  width: 90%;
  max-width: 400px;
  max-height: 80vh;
}

.tips-content {
  padding: 20px;
  text-align: center;
}

.tip-text {
  margin: 20px 0;
  padding: 20px;
  background: #f8f9ff;
  border-radius: 12px;
  font-size: 16px;
  line-height: 1.6;
  color: #4a5568;
}

.tips-controls {
  display: flex;
  gap: 10px;
  justify-content: center;
}
</style>