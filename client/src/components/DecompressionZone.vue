<template>
  <div class="decompression-zone">
    <button @click="close" class="close-btn">×</button>
    <h2>解压专区</h2>
    
    <div class="tabs">
      <button 
        :class="{ active: activeTab === 'games' }" 
        @click="activeTab = 'games'"
        class="tab-btn"
      >
        🎮 小游戏
      </button>
      <button 
        :class="{ active: activeTab === 'music' }" 
        @click="activeTab = 'music'"
        class="tab-btn"
      >
        🎵 舒缓音乐
      </button>
      <button 
        :class="{ active: activeTab === 'jokes' }" 
        @click="activeTab = 'jokes'"
        class="tab-btn"
      >
        😄 笑话
      </button>
    </div>

    <div class="tab-content">
      <!-- 小游戏入口 -->
      <div v-if="activeTab === 'games'" class="game-section">
        <h3>小游戏</h3>
        <div class="game-options">
          <div class="game-card" @click="openSnakeGame">
            <div class="game-icon">🐍</div>
            <h4>笑脸贪吃蛇</h4>
            <p>控制笑脸吃好心情，避开坏心情</p>
            <button class="play-btn">开始游戏</button>
          </div>
        </div>
      </div>

      <!-- 音乐播放 -->
      <div v-if="activeTab === 'music'" class="music-section">
        <h3>舒缓音乐</h3>
        <div class="music-controls">
          <button @click="playRandomMusic" class="music-btn" :disabled="isPlaying">
            🎵 随机播放
          </button>
          <button @click="stopMusic" class="music-btn" :disabled="!isPlaying">
            ⏹️ 停止
          </button>
        </div>
        <div v-if="currentMusic" class="music-info">
          <p>正在播放: {{ currentMusic }}</p>
        </div>
        <div class="music-list">
          <h4>音乐列表</h4>
          <ul>
            <li v-for="(music, index) in musicList" :key="index" class="music-item">
              {{ music }}
            </li>
          </ul>
        </div>
      </div>

      <!-- 笑话 -->
      <div v-if="activeTab === 'jokes'" class="jokes-section">
        <h3>每日一笑</h3>
        <div class="joke-container">
          <div class="joke-card">
            <p class="joke-text">{{ currentJoke }}</p>
          </div>
          <button @click="getRandomJoke" class="joke-btn">下一个笑话</button>
        </div>
        <div class="jokes-count">
          <p>已收录 {{ jokes.length }} 个笑话</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'DecompressionZone',
  props: {
    close: Function
  },
  data() {
    return {
      activeTab: 'games',
      

      
      // 音乐相关数据
      isPlaying: false,
      currentMusic: null,
      musicList: [
        '宁静的森林 - 自然白噪音',
        '轻柔钢琴曲 - 放松心情',
        '海浪声 - 海洋冥想',
        '鸟鸣清晨 - 大自然唤醒',
        '细雨声 - 助眠雨声'
      ],
      
      // 笑话数据
      currentJoke: '',
      jokes: [
        '为什么程序员总是分不清万圣节和圣诞节？因为 Oct 31 == Dec 25',
        '我有个程序员朋友，他女朋友说"如果你能让我开心就给你亲亲"，然后他写了一段代码...',
        '程序员最讨厌的购物网站是什么？拼多多，因为总是拼多多砍一刀',
        '为什么程序员喜欢黑暗模式？因为光会吸引bug',
        '程序员面试：面试官问"你最大的缺点是什么？"程序员回答"我太诚实了"面试官说"我不觉得这是缺点"程序员说"我管你他妈觉得呢"',
        '有一天，一个程序员去钓鱼，钓到一条鱼，鱼说："如果你放了我，我就实现你三个愿望。"程序员说："好啊，我的第一个愿望是..."鱼打断他："等等，我是说三个愿望，但你要先把我放回水里。"程序员说："哦，好的。"然后把鱼放回水里。鱼游了一圈回来："好了，现在你可以说你的三个愿望了。"程序员说："我的第一个愿望是..."鱼又打断他："等等，你要先把我钓上来。"程序员："..."',
        '为什么程序员总是把万圣节和圣诞节搞混？因为 OCT 31 = DEC 25',
        '程序员最浪漫的情话：while(true){I.love(you);}',
        '问：如何让一个程序员崩溃？答：让他看别人写的代码，还没有注释',
        '程序员的老婆让他去买几个鸡蛋，如果看到西瓜就买一个。结果程序员买了一个西瓜回来，老婆问："为什么只买一个西瓜？"程序员说："因为我看到了西瓜"',
        '为什么程序员总是分不清圣诞节和万圣节？因为 Oct 31 == Dec 25',
        '程序员去餐厅吃饭，服务员问："您要什么？"程序员说："给我来一个0x2A号的套餐"服务员："..."',
        '我有个程序员朋友，他女朋友生日，他送了她一个U盘，里面装着他写的爱情程序...结果女朋友打不开',
        '程序员最害怕什么？需求变更，而且是临下班前的需求变更',
        '问：程序员怎么表达"我爱你"？答：sudo marry me',
        '为什么程序员不喜欢大自然？因为那里有太多的bug',
        '程序员的老婆：你去买一斤苹果，如果看到西瓜就买一个。程序员买了一个西瓜回来，老婆：为什么买西瓜？程序员：因为我看到了西瓜',
        '程序员面试：请用一句话证明你工作经验丰富。"这个需求之前已经改过8次了"',
        '为什么程序员总是把伞忘在办公室？因为他们觉得没有雨就不会下雨',
        '程序员最讨厌的四件事：写文档、写注释、别人不写文档、别人不写注释',
        '我告诉程序员朋友："我电脑好像中病毒了"他说："重启试试"我说："重启过了"他说："那应该是硬件问题"',
        '程序员的老婆：你能去超市买些牛奶吗？如果他们有鸡蛋，买6个。程序员买了6盒牛奶回来，老婆：为什么买这么多牛奶？程序员：因为他们有鸡蛋',
        '为什么程序员不喜欢玩捉迷藏？因为好的程序员都会被git push',
        '程序员去理发店，理发师问："想要什么发型？"程序员："给我来一个404 Not Found"',
        '程序员最悲伤的事：代码能跑，但是不知道为什么能跑',
        '问：如何让程序员生气？答：把他的键盘换成Mac键盘',
        '程序员的老婆：你去买面包，如果看到酸奶就买一瓶。结果程序员买了一瓶酸奶回来，老婆：面包呢？程序员：因为你没说看到酸奶还要买面包',
        '为什么程序员总是分不清上午和下午？因为他们用的是24小时制',
        '程序员最浪漫的求婚：while (true) { me.marry(you); }',
        '我有个程序员朋友，他女朋友说"如果你能猜中我现在在想什么，我就亲你一下"程序员说"你在想我怎么这么帅"女朋友："不对"程序员："你在想这个需求什么时候能做完"',
        '为什么程序员不喜欢开车？因为他们总是想用Ctrl+Z倒车',
        '程序员去餐厅：给我来一份0x2A号套餐。服务员：我们只有1-10号套餐。程序员：那就来一份42号的',
        '程序员的老婆：你能去买些水果吗？如果看到苹果就买一些。程序员买了一些苹果回来，老婆：其他水果呢？程序员：因为你只说看到苹果就买一些',
        '为什么程序员总是把手机调成静音？因为他们怕听到bug的声音',
        '程序员最害怕的噩梦：生产环境出问题了，而且是在周五晚上',
        '问：程序员怎么表达"我很忙"？答：状态码：503 Service Unavailable',
        '程序员的老婆：你去超市买一斤土豆，如果看到西红柿就买两斤。结果程序员买了两斤土豆回来，老婆：为什么买两斤土豆？程序员：因为我看到了西红柿',
        '为什么程序员总是把咖啡洒在键盘上？因为他们想给代码加点风味',
        '程序员面试：你有什么优点？我：我写代码很少出bug。面试官：真的吗？程序员：真的，因为我很少写代码',
        '程序员的老婆：你能去买鸡蛋吗？如果看到香蕉就买一串。程序员买了一串香蕉回来，老婆：鸡蛋呢？程序员：因为你没说看到香蕉还要买鸡蛋',
        '为什么程序员不喜欢去海滩？因为那里有太多的sandbox',
        '程序员最讨厌的话：这个需求很简单，怎么实现我不管',
        '我告诉程序员："我电脑好卡"他说："你试试清理一下缓存"我说："清理过了"他说："那应该是你的问题"',
        '程序员的老婆：你去买面包，如果看到牛奶就买一盒。结果程序员买了一盒牛奶回来，老婆：面包呢？程序员：因为你没说看到牛奶还要买面包',
        '为什么程序员总是把遥控器当成鼠标？因为肌肉记忆',
        '程序员最幸福的时刻：代码一次编译通过，而且没有warning',
        '程序员的老婆：你能去买些水果吗？如果看到苹果就买一些，如果看到橙子也买一些。程序员买了一些苹果和橙子回来，老婆：香蕉呢？程序员：因为你没说看到香蕉',
        '为什么程序员不喜欢逛街？因为他们觉得所有的mall都是shopping cart',
        '程序员面试：你期望薪资是多少？程序员：我希望是float类型，可以自动调整',
        '程序员的老婆：你去买一斤面条，如果看到酱油就买一瓶。结果程序员买了一瓶酱油回来，老婆：面条呢？程序员：因为你没说看到酱油还要买面条',
        '为什么程序员总是把袜子穿反？因为他们觉得0和1没有区别',
        '程序员最害怕的动物：八爪鱼，因为看起来像octopus，让他们想到octal',
        '程序员的老婆：你能去买些蔬菜吗？如果看到胡萝卜就买一些。程序员买了一些胡萝卜回来，老婆：其他蔬菜呢？程序员：因为你只说看到胡萝卜',
        '为什么程序员不喜欢下雨天？因为怕代码被淋湿',
        '程序员最自豪的事：我写的代码只有我能看懂',
        '程序员的老婆：你去买牛奶，如果看到鸡蛋就买六个。程序员买了六盒牛奶回来，老婆：为什么买六盒牛奶？程序员：因为他们有鸡蛋',
        '为什么程序员总是把牙膏挤在牙刷背上？因为他们习惯从0开始计数',
        '程序员面试：你为什么要离职？程序员：因为公司的咖啡机总是返回404',
        '程序员的老婆：你能去买些水果吗？如果看到苹果就买一些，看到香蕉也买一些。程序员买了一些苹果和香蕉回来，老婆：葡萄呢？程序员：因为你没说看到葡萄',
        '为什么程序员不喜欢看电影？因为他们总是想暂停看源代码',
        '程序员最讨厌的天气：雷阵雨，因为怕闪电打到服务器',
        '程序员的老婆：你去买面包，如果看到黄油就买一块。结果程序员买了一块黄油回来，老婆：面包呢？程序员：因为你没说看到黄油还要买面包',
        '为什么程序员总是把钥匙忘在门上？因为他们觉得auto-commit了',
        '程序员面试：你有什么缺点？程序员：我太追求完美了。面试官：这不算缺点吧？程序员：我管你他妈觉得呢',
        '程序员的老婆：你能去买鸡蛋吗？如果看到西红柿就买一斤。程序员买了一斤西红柿回来，老婆：鸡蛋呢？程序员：因为你没说看到西红柿还要买鸡蛋',
        '为什么程序员不喜欢养宠物？因为他们怕宠物踩到键盘删掉代码',
        '程序员最幸福的梦想：所有的需求都有详细文档',
        '程序员的老婆：你去买土豆，如果看到青椒就买一些。程序员买了一些青椒回来，老婆：土豆呢？程序员：因为你没说看到青椒还要买土豆',
        '为什么程序员总是把手机放在冰箱里？因为他们想给CPU降温',
        '程序员面试：你如何处理压力？程序员：我通常写一个死循环，然后看电脑卡死',
        '程序员的老婆：你能去买些水果吗？如果看到西瓜就买一个。程序员买了一个西瓜回来，老婆：其他水果呢？程序员：因为你只说看到西瓜',
        '为什么程序员不喜欢去健身房？因为他们觉得跑步机就是while(true)',
        '程序员最讨厌的声音：编译错误的beep声',
        '程序员的老婆：你去买牛奶，如果看到酸奶就买一瓶。结果程序员买了一瓶酸奶回来，老婆：牛奶呢？程序员：因为你没说看到酸奶还要买牛奶',
        '为什么程序员总是把书倒着放？因为他们习惯little-endian',
        '程序员面试：你为什么要当程序员？程序员：因为这样就不用和人打交道了',
        '程序员的老婆：你能去买鸡蛋吗？如果看到鸭蛋就买一些。程序员买了一些鸭蛋回来，老婆：鸡蛋呢？程序员：因为你没说看到鸭蛋还要买鸡蛋',
        '为什么程序员不喜欢喝酒？因为他们怕酒后写代码出bug',
        '程序员最害怕的事：项目经理说"这个需求很简单"',
        '程序员的老婆：你去买面条，如果看到饺子就买一斤。结果程序员买了一斤饺子回来，老婆：面条呢？程序员：因为你没说看到饺子还要买面条',
        '为什么程序员总是把遥控器当手机？因为形状差不多',
        '程序员面试：你有什么特长？程序员：我特别擅长找借口解释为什么代码还没写完',
        '程序员的老婆：你能去买些蔬菜吗？如果看到白菜就买一些。程序员买了一些白菜回来，老婆：其他蔬菜呢？程序员：因为你只说看到白菜',
        '为什么程序员不喜欢过节？因为要写节日祝福代码',
        '程序员最讨厌的交通方式：地铁，因为总是要merge',
        '程序员的老婆：你去买面包，如果看到蛋糕就买一个。结果程序员买了一个蛋糕回来，老婆：面包呢？程序员：因为你没说看到蛋糕还要买面包',
        '为什么程序员总是把鞋子穿错脚？因为他们觉得left和right只是约定',
        '程序员面试：你如何看待加班？程序员：我觉得加班就像递归，没有终止条件就会栈溢出',
        '程序员的老婆：你能去买鸡蛋吗？如果看到鹌鹑蛋就买一些。程序员买了一些鹌鹑蛋回来，老婆：鸡蛋呢？程序员：因为你没说看到鹌鹑蛋还要买鸡蛋',
        '为什么程序员不喜欢看电视？因为他们总觉得遥控器应该用API控制',
        '程序员最幸福的时刻：发现bug是别人的代码',
        '程序员的老婆：你去买土豆，如果看到红薯就买一些。程序员买了一些红薯回来，老婆：土豆呢？程序员：因为你没说看到红薯还要买土豆',
        '为什么程序员总是把钱包忘在家里？因为他们觉得有digital wallet就够了',
        '程序员面试：你最大的成就是什么？程序员：我写过一行代码，至今没有人能看懂',
        '程序员的老婆：你能去买些水果吗？如果看到荔枝就买一些。程序员买了一些荔枝回来，老婆：其他水果呢？程序员：因为你只说看到荔枝',
        '为什么程序员不喜欢早起？因为他们觉得AM和PM都是时间，没什么区别',
        '程序员最讨厌的食物： spaghetti code',
        '程序员的老婆：你去买牛奶，如果看到豆奶就买一盒。结果程序员买了一盒豆奶回来，老婆：牛奶呢？程序员：因为你没说看到豆奶还要买牛奶',
        '为什么程序员总是把眼镜戴反？因为他们觉得perspective可以调整',
        '程序员面试：你如何处理冲突？程序员：我通常git push --force',
        '程序员的老婆：你能去买鸡蛋吗？如果看到鹅蛋就买一些。程序员买了一些鹅蛋回来，老婆：鸡蛋呢？程序员：因为你没说看到鹅蛋还要买鸡蛋',
        '为什么程序员不喜欢下雨？因为怕服务器机房漏水',
        '程序员最幸福的幻想：产品经理说"这个需求不急了"',
        '程序员的老婆：你去买面条，如果看到米粉就买一些。程序员买了一些米粉回来，老婆：面条呢？程序员：因为你没说看到米粉还要买面条',
        '为什么程序员总是把帽子戴反？因为他们觉得orientation不重要',
        '程序员面试：你为什么要选择我们公司？程序员：因为你们公司的WiFi密码很简单'
      ]
    }
  },
  mounted() {
    this.getRandomJoke();
  },
  beforeUnmount() {
    // 清理工作（如果有的话）
  },
  methods: {
    // 打开贪吃蛇游戏
    openSnakeGame() {
      this.$emit('open-snake-game');
    },
    
    // 音乐方法
    playRandomMusic() {
      this.isPlaying = true;
      const randomIndex = Math.floor(Math.random() * this.musicList.length);
      this.currentMusic = this.musicList[randomIndex];
      
      // 模拟音乐播放
      setTimeout(() => {
        this.isPlaying = false;
        this.currentMusic = null;
      }, 10000);
    },
    
    stopMusic() {
      this.isPlaying = false;
      this.currentMusic = null;
    },
    
    // 笑话方法
    getRandomJoke() {
      const randomIndex = Math.floor(Math.random() * this.jokes.length);
      this.currentJoke = this.jokes[randomIndex];
    }
  }
}
</script>

<style scoped>
.decompression-zone {
  position: relative;
  padding: 20px;
  max-width: 500px;
  margin: 0 auto;
}

.close-btn {
  position: absolute;
  top: 10px;
  right: 10px;
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #666;
}

.close-btn:hover {
  color: #333;
}

h2 {
  text-align: center;
  margin-bottom: 20px;
  color: #333;
}

.tabs {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-bottom: 20px;
}

.tab-btn {
  padding: 10px 20px;
  border: 2px solid #e0e0e0;
  border-radius: 20px;
  background: white;
  cursor: pointer;
  transition: all 0.3s;
}

.tab-btn:hover {
  border-color: #667eea;
}

.tab-btn.active {
  background: #667eea;
  color: white;
  border-color: #667eea;
}

.tab-content {
  min-height: 300px;
}

/* 游戏样式 */
.game-section {
  text-align: center;
}

.game-container {
  position: relative;
}

.game-canvas {
  border: 2px solid #333;
  border-radius: 8px;
  background: #f8f9ff;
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

/* 音乐样式 */
.music-section {
  text-align: center;
}

.music-controls {
  margin: 20px 0;
}

.music-btn {
  padding: 10px 20px;
  margin: 0 5px;
  border: 2px solid #667eea;
  border-radius: 8px;
  background: white;
  color: #667eea;
  cursor: pointer;
}

.music-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.music-btn:hover:not(:disabled) {
  background: #667eea;
  color: white;
}

.music-info {
  margin: 15px 0;
  padding: 10px;
  background: #e8f5e8;
  border-radius: 8px;
  color: #2e7d32;
}

.music-list {
  margin-top: 20px;
  text-align: left;
}

.music-list h4 {
  margin-bottom: 10px;
  color: #333;
}

.music-item {
  padding: 5px 0;
  border-bottom: 1px solid #f0f0f0;
}

/* 笑话样式 */
.jokes-section {
  text-align: center;
}

.joke-container {
  margin: 20px 0;
}

.joke-card {
  background: #fff9c4;
  padding: 20px;
  border-radius: 12px;
  margin-bottom: 15px;
  min-height: 100px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.joke-text {
  font-size: 16px;
  line-height: 1.6;
  color: #333;
  margin: 0;
}

.joke-btn {
  padding: 10px 20px;
  background: #ff9800;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.joke-btn:hover {
  background: #f57c00;
}

.jokes-count {
  margin-top: 15px;
  color: #666;
  font-size: 14px;
}
</style>