<template>
  <div class="snake-game-window">
    <div class="window-header">
      <h3>笑脸贪吃蛇</h3>
      <button @click="close" class="close-btn">×</button>
    </div>
    
    <div class="game-container">
      <canvas ref="gameCanvas" width="400" height="400" class="game-canvas"></canvas>
      <div v-if="!gameStarted" class="game-controls">
        <button @click="startGame" class="start-btn">开始游戏</button>
      </div>
      <div v-if="gameOver" class="game-over">
        <h4>游戏结束！</h4>
        <p>得分: {{ score }}</p>
        <button @click="resetGame" class="restart-btn">重新开始</button>
      </div>
      <div class="game-instructions">
        <p>🎯 吃掉 <span class="good-mood">😊 好心情</span> 增加笑脸</p>
        <p>⚠️ 吃掉 <span class="bad-mood">😢 坏心情</span> 减少2个笑脸</p>
        <p>🚫 碰到边界或全是😢时游戏结束</p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'SnakeGame',
  props: {
    close: Function
  },
  data() {
    return {
      gameStarted: false,
      gameOver: false,
      score: 0,
      snake: [],
      food: null,
      badFood: null,
      direction: 'right',
      gameLoop: null,
      canvasContext: null
    }
  },
  mounted() {
    this.initGame();
  },
  beforeUnmount() {
    this.stopGame();
  },
  methods: {
    initGame() {
      this.canvasContext = this.$refs.gameCanvas.getContext('2d');
      this.resetGame();
    },
    
    startGame() {
      this.gameStarted = true;
      this.gameOver = false;
      this.gameLoop = setInterval(this.updateGame, 150);
      window.addEventListener('keydown', this.handleKeyPress);
    },
    
    stopGame() {
      if (this.gameLoop) {
        clearInterval(this.gameLoop);
        this.gameLoop = null;
      }
      window.removeEventListener('keydown', this.handleKeyPress);
    },
    
    resetGame() {
      this.stopGame();
      this.gameStarted = false;
      this.gameOver = false;
      this.score = 0;
      this.snake = [
        { x: 10, y: 10, type: 'smile' },
        { x: 9, y: 10, type: 'smile' },
        { x: 8, y: 10, type: 'smile' }
      ];
      this.generateFood();
      this.generateBadFood();
      this.direction = 'right';
      this.renderGame();
    },
    
    generateFood() {
      const x = Math.floor(Math.random() * 20);
      const y = Math.floor(Math.random() * 20);
      this.food = { x, y, type: 'good' };
    },
    
    generateBadFood() {
      const x = Math.floor(Math.random() * 20);
      const y = Math.floor(Math.random() * 20);
      this.badFood = { x, y, type: 'bad' };
    },
    
    handleKeyPress(event) {
      switch(event.key) {
        case 'ArrowUp':
          if (this.direction !== 'down') this.direction = 'up';
          break;
        case 'ArrowDown':
          if (this.direction !== 'up') this.direction = 'down';
          break;
        case 'ArrowLeft':
          if (this.direction !== 'right') this.direction = 'left';
          break;
        case 'ArrowRight':
          if (this.direction !== 'left') this.direction = 'right';
          break;
      }
    },
    
    updateGame() {
      if (this.gameOver) return;
      
      // 移动蛇头
      const head = { ...this.snake[0] };
      switch(this.direction) {
        case 'up': head.y--; break;
        case 'down': head.y++; break;
        case 'left': head.x--; break;
        case 'right': head.x++; break;
      }
      
      // 检查边界碰撞
      if (head.x < 0 || head.x >= 20 || head.y < 0 || head.y >= 20) {
        this.gameOver = true;
        return;
      }
      
      // 检查自身碰撞
      if (this.snake.some(segment => segment.x === head.x && segment.y === head.y)) {
        this.gameOver = true;
        return;
      }
      
      // 检查食物碰撞
      let ateGood = false;
      let ateBad = false;
      
      if (head.x === this.food.x && head.y === this.food.y) {
        ateGood = true;
        this.score += 1;
        this.generateFood();
      }
      
      if (head.x === this.badFood.x && head.y === this.badFood.y) {
        ateBad = true;
        this.score = Math.max(0, this.score - 2);
        this.generateBadFood();
        
        // 将最后面的2个笑脸变成哭脸（如果有的话）
        let changedCount = 0;
        for (let i = this.snake.length - 1; i >= 0 && changedCount < 2; i--) {
          if (this.snake[i].type === 'smile') {
            this.snake[i].type = 'cry';
            changedCount++;
          }
        }
        
        // 如果蛇身长度超过2，需要移除2个笑脸
        if (!ateGood && this.snake.length > 2) {
          this.snake.pop(); // 移除一个
          if (this.snake.length > 2) {
            this.snake.pop(); // 再移除一个
          }
        }
      }
      
      // 移动蛇
      this.snake.unshift(head);
      if (!ateGood && !ateBad) {
        this.snake.pop();
      }
      
      // 检查是否所有都是哭脸
      const allCry = this.snake.every(segment => segment.type === 'cry');
      if (allCry) {
        this.gameOver = true;
        return;
      }
      
      this.renderGame();
    },
    
    renderGame() {
      const ctx = this.canvasContext;
      const canvas = this.$refs.gameCanvas;
      
      // 清空画布
      ctx.fillStyle = '#f0f8ff';
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      
      // 绘制网格
      ctx.strokeStyle = '#e0e0e0';
      ctx.lineWidth = 0.5;
      for (let i = 0; i <= 20; i++) {
        ctx.beginPath();
        ctx.moveTo(i * 20, 0);
        ctx.lineTo(i * 20, 400);
        ctx.stroke();
        
        ctx.beginPath();
        ctx.moveTo(0, i * 20);
        ctx.lineTo(400, i * 20);
        ctx.stroke();
      }
      
      // 绘制蛇
      this.snake.forEach((segment, index) => {
        ctx.font = '16px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        
        if (segment.type === 'smile') {
          ctx.fillStyle = '#4CAF50';
          ctx.fillText('😊', segment.x * 20 + 10, segment.y * 20 + 10);
        } else {
          ctx.fillStyle = '#F44336';
          ctx.fillText('😢', segment.x * 20 + 10, segment.y * 20 + 10);
        }
      });
      
      // 绘制好心情
      ctx.font = '16px Arial';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillStyle = '#4CAF50';
      ctx.fillText('😊', this.food.x * 20 + 10, this.food.y * 20 + 10);
      
      // 绘制坏心情
      ctx.fillStyle = '#F44336';
      ctx.fillText('😢', this.badFood.x * 20 + 10, this.badFood.y * 20 + 10);
      
      // 显示分数
      ctx.fillStyle = '#333';
      ctx.font = '14px Arial';
      ctx.textAlign = 'left';
      ctx.fillText(`得分: ${this.score}`, 10, 390);
    }
  }
}
</script>

<style scoped>
.snake-game-window {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: white;
  border-radius: 12px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
  z-index: 1001;
  min-width: 450px;
}

.window-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  border-bottom: 1px solid #e0e0e0;
  background: #f8f9ff;
  border-radius: 12px 12px 0 0;
}

.window-header h3 {
  margin: 0;
  color: #333;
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

.game-container {
  padding: 20px;
  text-align: center;
}

.game-canvas {
  border: 2px solid #333;
  border-radius: 8px;
  background: #f8f9ff;
  margin-bottom: 15px;
}

.game-controls {
  margin: 15px 0;
}

.start-btn {
  padding: 10px 20px;
  background: #4CAF50;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 16px;
}

.start-btn:hover {
  background: #45a049;
}

.game-over {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: rgba(255, 255, 255, 0.95);
  padding: 20px;
  border-radius: 12px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
  z-index: 10;
}

.restart-btn {
  padding: 10px 20px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  margin-top: 10px;
}

.restart-btn:hover {
  background: #5a6fd8;
}

.game-instructions {
  margin-top: 15px;
  padding: 15px;
  background: #f8f9ff;
  border-radius: 8px;
  text-align: left;
}

.good-mood {
  color: #4CAF50;
  font-weight: bold;
}

.bad-mood {
  color: #F44336;
  font-weight: bold;
}
</style>