// Vercel Serverless Function 入口文件
const app = require('../server/index.js');

module.exports = (req, res) => {
  // 移除原始的app.listen，让Vercel处理请求
  return app(req, res);
};