<template>
  <div class="study-tips">
    <div class="tips-header">
      <h3>📚 学习压力贴士</h3>
      <button @click="closeTips" class="close-btn">×</button>
    </div>
    <p class="tips-subtitle">帮助你更好地管理学习压力</p>

    <div class="tip-content">
      <div class="tip-text">
        <p>{{ currentTip }}</p>
      </div>
      
      <div class="tip-meta">
        <span class="tip-counter">贴士 {{ currentIndex + 1 }} / {{ tipsList.length }}</span>
      </div>
    </div>

    <div class="tips-controls">
      <button @click="prevTip" :disabled="currentIndex === 0" class="nav-btn">
        ◀️ 上一个
      </button>
      <button @click="nextTip" :disabled="currentIndex === tipsList.length - 1" class="nav-btn">
        下一个 ▶️
      </button>
    </div>

    <div class="tips-actions">
      <button @click="randomTip" class="random-btn">
        🎲 随机贴士
      </button>
    </div>

    <div class="tips-info">
      <p>💡 提示：每天查看一条贴士，帮助改善学习习惯</p>
    </div>
  </div>
</template>

<script>
import { studyTips } from '../data/tipsData.js';

export default {
  name: 'StudyTips',
  data() {
    return {
      currentIndex: 0,
      tipsList: studyTips
    };
  },
  computed: {
    currentTip() {
      return this.tipsList[this.currentIndex];
    }
  },
  mounted() {
    this.showRandomTip();
  },
  methods: {
    showRandomTip() {
      const randomIndex = Math.floor(Math.random() * this.tipsList.length);
      this.currentIndex = randomIndex;
    },
    nextTip() {
      if (this.currentIndex < this.tipsList.length - 1) {
        this.currentIndex++;
      }
    },
    prevTip() {
      if (this.currentIndex > 0) {
        this.currentIndex--;
      }
    },
    randomTip() {
      this.showRandomTip();
    },
    closeTips() {
      this.$emit('close');
    }
  }
};
</script>

<style scoped>
.study-tips {
  padding: 20px;
  max-width: 400px;
  margin: 0 auto;
}

.tips-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.tips-header h3 {
  margin: 0;
  color: #2c5282;
}

.close-btn {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #666;
  padding: 0;
  width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.close-btn:hover {
  color: #333;
  background: #f0f0f0;
  border-radius: 50%;
}

.tips-subtitle {
  text-align: center;
  margin: 0 0 25px 0;
  color: #666;
  font-size: 14px;
}

.tip-content {
  margin: 25px 0;
}

.tip-text {
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 16px;
  color: white;
  text-align: center;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

.tip-text p {
  margin: 0;
  font-size: 16px;
  line-height: 1.6;
  font-weight: 500;
}

.tip-meta {
  text-align: center;
  margin-top: 12px;
}

.tip-counter {
  font-size: 12px;
  color: #666;
}

.tips-controls {
  display: flex;
  gap: 15px;
  justify-content: center;
  margin: 20px 0;
}

.nav-btn {
  padding: 10px 20px;
  border: 2px solid #667eea;
  border-radius: 8px;
  background: white;
  color: #667eea;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.nav-btn:hover:not(:disabled) {
  background: #667eea;
  color: white;
}

.nav-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.tips-actions {
  text-align: center;
  margin: 20px 0;
}

.random-btn {
  padding: 12px 24px;
  border: 2px solid #ff6b6b;
  border-radius: 8px;
  background: white;
  color: #ff6b6b;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.random-btn:hover {
  background: #ff6b6b;
  color: white;
}

.tips-info {
  text-align: center;
  margin-top: 25px;
  padding: 12px;
  background: #f8f9ff;
  border-radius: 8px;
}

.tips-info p {
  margin: 0;
  font-size: 12px;
  color: #666;
}
</style>