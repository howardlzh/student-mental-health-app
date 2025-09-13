// 部署配置测试脚本
const fs = require('fs');
const path = require('path');

console.log('🔍 检查部署配置...\n');

// 检查必要文件
const requiredFiles = [
  'vercel.json',
  'api/index.js', 
  'client/vite.config.js',
  'server/index.js',
  'client/src/App.vue'
];

let allFilesExist = true;

requiredFiles.forEach(file => {
  if (fs.existsSync(file)) {
    console.log(`✅ ${file} 存在`);
  } else {
    console.log(`❌ ${file} 缺失`);
    allFilesExist = false;
  }
});

// 检查API配置修改
const appVueContent = fs.readFileSync('client/src/App.vue', 'utf8');
if (appVueContent.includes('import.meta.env.VITE_API_URL')) {
  console.log('✅ 前端API配置已修改为环境变量');
} else {
  console.log('❌ 前端API配置未修改');
  allFilesExist = false;
}

// 检查Vercel配置
const vercelConfig = JSON.parse(fs.readFileSync('vercel.json', 'utf8'));
if (vercelConfig.builds && vercelConfig.routes) {
  console.log('✅ Vercel配置正确');
} else {
  console.log('❌ Vercel配置不完整');
  allFilesExist = false;
}

console.log('\n📊 检查结果:');
if (allFilesExist) {
  console.log('🎉 所有部署配置检查通过！可以开始部署');
  console.log('\n🚀 下一步:');
  console.log('1. 运行: npm install -g vercel');
  console.log('2. 运行: vercel login');
  console.log('3. 运行: vercel');
} else {
  console.log('⚠️  部分配置存在问题，请检查上述错误');
}

process.exit(allFilesExist ? 0 : 1);