<template>
  <div class="mindfulness-exercise">
    <div class="exercise-header">
      <h3>🧘 正念小练习</h3>
      <button @click="closeExercise" class="close-btn">×</button>
    </div>
    <div class="timer-display">
      <div class="timer" v-if="!isPlaying">准备开始</div>
      <div class="timer" v-else>{{ formatTime(elapsedTime) }}</div>
    </div>

    <div class="audio-player">
      <p>🎵 2分钟正念引导</p>
      <div class="audio-controls">
        <button @click="startExercise" :disabled="isPlaying" class="play-btn">
          ▶️ 开始练习
        </button>
        <button @click="pauseExercise" :disabled="!isPlaying" class="pause-btn">
          ⏸️ 暂停
        </button>
      </div>
    </div>

    <div class="mindfulness-text">
      <h4>正念练习指导：</h4>
      <ol>
        <li>找一个安静舒适的地方坐下</li>
        <li>闭上眼睛，深呼吸3次</li>
        <li>将注意力集中在呼吸上</li>
        <li>感受空气进出身体的感觉</li>
        <li>如果思绪飘走，温柔地带回呼吸</li>
        <li>保持2分钟的正念状态</li>
      </ol>
    </div>

    <div class="exercise-status">
      <p v-if="isPlaying" class="status-active">练习进行中...</p>
      <p v-else class="status-ready">点击开始进行正念练习</p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'MindfulnessExercise',
  data() {
    return {
      isPlaying: false,
      elapsedTime: 0,
      exerciseInterval: null,
      totalDuration: 120 // 2分钟
    };
  },
  methods: {
    startExercise() {
      this.isPlaying = true;
      this.elapsedTime = 0;
      
      this.exerciseInterval = setInterval(() => {
        this.elapsedTime++;
        if (this.elapsedTime >= this.totalDuration) {
          this.completeExercise();
        }
      }, 1000);
    },
    pauseExercise() {
      this.isPlaying = false;
      if (this.exerciseInterval) {
        clearInterval(this.exerciseInterval);
        this.exerciseInterval = null;
      }
    },
    completeExercise() {
      this.isPlaying = false;
      if (this.exerciseInterval) {
        clearInterval(this.exerciseInterval);
        this.exerciseInterval = null;
      }
      alert('正念练习完成！感觉如何？');
    },
    closeExercise() {
      if (this.exerciseInterval) {
        clearInterval(this.exerciseInterval);
        this.exerciseInterval = null;
      }
      this.$emit('close');
    },
    formatTime(seconds) {
      const mins = Math.floor(seconds / 60);
      const secs = seconds % 60;
      return `${mins}:${secs < 10 ? '0' : ''}${secs}`;
    }
  },
  beforeUnmount() {
    if (this.exerciseInterval) {
      clearInterval(this.exerciseInterval);
    }
  }
};
</script>

<style scoped>
.mindfulness-exercise {
  padding: 20px;
  max-width: 400px;
  margin: 0 auto;
}

.exercise-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  position: relative;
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

.timer-display {
  text-align: center;
  margin-bottom: 20px;
}

.exercise-header h3 {
  margin: 0 0 10px 0;
  color: #2c5282;
}

.timer {
  font-size: 18px;
  font-weight: bold;
  color: #4a5568;
}

.audio-player {
  margin: 20px 0;
  padding: 15px;
  background: #f8f9ff;
  border-radius: 12px;
  text-align: center;
}

.audio-player p {
  margin: 0 0 15px 0;
  font-size: 16px;
  color: #4a5568;
}

.audio-controls {
  display: flex;
  gap: 10px;
  justify-content: center;
}

.play-btn, .pause-btn {
  padding: 12px 20px;
  border: 2px solid #667eea;
  border-radius: 8px;
  background: white;
  color: #667eea;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.play-btn:hover:not(:disabled), 
.pause-btn:hover:not(:disabled) {
  background: #667eea;
  color: white;
}

.play-btn:disabled, 
.pause-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.mindfulness-text {
  margin: 20px 0;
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
  line-height: 1.5;
}

.exercise-status {
  text-align: center;
  margin-top: 20px;
}

.status-active {
  color: #4CAF50;
  font-weight: bold;
}

.status-ready {
  color: #666;
}
</style>