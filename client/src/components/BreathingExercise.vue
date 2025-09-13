<template>
  <div class="breathing-exercise">
    <div class="exercise-header">
      <div class="rounds">回合: {{ rounds }}</div>
      <div class="timer">{{ formatTime(elapsedTime) }}</div>
    </div>

    <div v-if="showCountdown" class="countdown">
      {{ countdown }}
    </div>

    <div 
      v-if="!showCountdown" 
      class="breathing-circle" 
      :style="{
        width: circleSize + 'px',
        height: circleSize + 'px',
        backgroundColor: circleColor
      }"
    >
      <div class="breathing-text">{{ breathingText }}</div>
      <div class="breathing-timer">{{ countdown }}</div>
    </div>

    <div class="encouragement">{{ encouragement }}</div>
  </div>
</template>

<script>
export default {
  name: 'BreathingExercise',
  data() {
    return {
      showCountdown: true,
      countdown: 3,
      breathingText: '吸气',
      circleSize: 100,
      circleColor: 'rgba(173, 216, 230, 0.7)',
      isInhaling: true,
      rounds: 0,
      elapsedTime: 0,
      encouragement: '准备好开始呼吸练习吧！',
      encouragements: [
        '做得很棒！继续坚持！',
        '深呼吸有助于放松身心',
        '专注于你的呼吸',
        '你已经坚持了很长时间！',
        '每一次呼吸都让你更平静'
      ],
      countdownInterval: null,
      breathingInterval: null,
      timerInterval: null
    };
  },
  mounted() {
    this.startExercise();
  },
  beforeUnmount() {
    this.clearIntervals();
  },
  methods: {
    startExercise() {
      this.clearIntervals();
      
      // 初始倒计时
      this.countdownInterval = setInterval(() => {
        this.countdown--;
        if (this.countdown === 0) {
          clearInterval(this.countdownInterval);
          this.showCountdown = false;
          this.startBreathing();
          this.startTimer();
        }
      }, 1000);
    },
    startBreathing() {
      this.countdown = 3;
      this.isInhaling = true;
      this.breathingText = '吸气';
      this.circleSize = 100;
      
      this.breathingInterval = setInterval(() => {
        this.countdown--;
        
        if (this.isInhaling) {
          this.circleSize += 20; // 吸气时圆形变大
        } else {
          this.circleSize -= 20; // 呼气时圆形变小
        }
        
        if (this.countdown === 0) {
          if (this.isInhaling) {
            // 切换到呼气
            this.isInhaling = false;
            this.breathingText = '呼气';
            this.countdown = 3;
          } else {
            // 完成一轮呼吸
            this.isInhaling = true;
            this.breathingText = '吸气';
            this.countdown = 3;
            this.rounds++;
            this.updateEncouragement();
          }
        }
      }, 1000);
    },
    startTimer() {
      this.timerInterval = setInterval(() => {
        this.elapsedTime++;
      }, 1000);
    },
    updateEncouragement() {
      const randomIndex = Math.floor(Math.random() * this.encouragements.length);
      this.encouragement = this.encouragements[randomIndex];
    },
    clearIntervals() {
      if (this.countdownInterval) clearInterval(this.countdownInterval);
      if (this.breathingInterval) clearInterval(this.breathingInterval);
      if (this.timerInterval) clearInterval(this.timerInterval);
    },
    formatTime(seconds) {
      const mins = Math.floor(seconds / 60);
      const secs = seconds % 60;
      return `${mins}:${secs < 10 ? '0' : ''}${secs}`;
    }
  }
};
</script>

<style scoped>
.breathing-exercise {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40px 20px;
  background-color: #f8f9fa;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  margin: 20px auto;
  max-width: 500px;
}

.exercise-header {
  width: 100%;
  display: flex;
  justify-content: space-between;
  margin-bottom: 30px;
  font-size: 18px;
  font-weight: bold;
}

.countdown {
  font-size: 72px;
  font-weight: bold;
  color: #4a90e2;
}

.breathing-circle {
  border-radius: 50%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  transition: all 1s ease;
  box-shadow: 0 0 20px rgba(173, 216, 230, 0.5);
}

.breathing-text {
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 10px;
  color: #333;
}

.breathing-timer {
  font-size: 36px;
  font-weight: bold;
  color: #333;
}

.encouragement {
  margin-top: 40px;
  font-size: 16px;
  color: #666;
  text-align: center;
  max-width: 80%;
}
</style>