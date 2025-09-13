// 云开发函数配置
const tcb = require('@cloudbase/node-sdk')

exports.main = async (event, context) => {
  const app = tcb.init({ env: context.namespace })
  const db = app.database()
  
  // 这里替换原来的SQLite数据库操作
  // 示例：查询心情记录
  if (event.path === '/mood/trend') {
    const result = await db.collection('user_moods').get()
    return { data: result.data }
  }
  
  return { message: 'API endpoint not found' }
}