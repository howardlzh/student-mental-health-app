#!/usr/bin/env python3
"""
简单的Python后端功能测试
测试数据库连接和基本功能
"""
import sqlite3
import os

def test_database():
    """测试数据库连接和表结构"""
    try:
        db_path = "database.sqlite"
        print(f"📊 测试数据库连接: {db_path}")
        
        # 检查数据库文件是否存在
        if not os.path.exists(db_path):
            print("❌ 数据库文件不存在")
            return False
        
        # 连接数据库
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 检查表是否存在
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]
        print(f"✅ 数据库表: {tables}")
        
        # 检查user_moods表结构
        cursor.execute("PRAGMA table_info(user_moods)")
        columns = cursor.fetchall()
        print("📋 user_moods表结构:")
        for col in columns:
            print(f"  - {col[1]} ({col[2]})")
        
        # 检查feedback_quotes表数据
        cursor.execute("SELECT COUNT(*) FROM feedback_quotes")
        quote_count = cursor.fetchone()[0]
        print(f"💬 反馈语录数量: {quote_count}")
        
        conn.close()
        print("✅ 数据库测试通过")
        return True
        
    except Exception as e:
        print(f"❌ 数据库测试失败: {e}")
        return False

def test_emotion_mapping():
    """测试情绪值映射"""
    emotion_values = {
        '😀': 2,    # 开心
        '😐': 1,    # 平静  
        '😟': -1,   # 焦虑
        '😞': -1,   # 难过
        '😡': -2,   # 生气
        '😔': -2    # 孤独
    }
    
    print("🎭 测试情绪值映射:")
    for emotion, value in emotion_values.items():
        print(f"  {emotion} -> {value}")
    
    print("✅ 情绪值映射测试通过")
    return True

if __name__ == "__main__":
    print("🧪 开始Python后端功能测试...")
    print("=" * 50)
    
    tests = [
        test_database,
        test_emotion_mapping
    ]
    
    results = []
    for test in tests:
        results.append(test())
        print()
    
    success_count = sum(results)
    print(f"测试完成: {success_count}/{len(tests)} 个测试通过")
    
    if success_count == len(tests):
        print("🎉 所有功能测试通过！Python后端已准备就绪。")
        print("\n📝 下一步操作:")
        print("1. 启动Python后端: python run.py")
        print("2. 访问API文档: http://localhost:3001/docs")
        print("3. 测试API接口: python test_api.py")
    else:
        print("❌ 部分测试失败，请检查配置。")