import requests
import json

BASE_URL = "http://localhost:3001"

def test_health():
    """测试健康检查接口"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"健康检查: {response.status_code} - {response.json()}")
        return True
    except Exception as e:
        print(f"健康检查失败: {e}")
        return False

def test_random_feedback():
    """测试随机反馈接口"""
    try:
        response = requests.get(f"{BASE_URL}/feedback/random")
        print(f"随机反馈: {response.status_code} - {response.json()}")
        return True
    except Exception as e:
        print(f"随机反馈失败: {e}")
        return False

def test_mood_trend():
    """测试情绪趋势接口"""
    try:
        # 使用测试用户ID
        test_user_id = "test_user_123"
        response = requests.get(f"{BASE_URL}/mood/trend?user_id={test_user_id}")
        print(f"情绪趋势: {response.status_code} - 数据长度: {len(response.json())}")
        return True
    except Exception as e:
        print(f"情绪趋势失败: {e}")
        return False

def test_submit_mood():
    """测试提交心情接口"""
    try:
        test_data = {
            "user_id": "test_user_123",
            "emotion": "😀",
            "text": "测试心情提交"
        }
        response = requests.post(f"{BASE_URL}/mood/submit", json=test_data)
        print(f"提交心情: {response.status_code} - {response.json()}")
        return True
    except Exception as e:
        print(f"提交心情失败: {e}")
        return False

if __name__ == "__main__":
    print("开始测试Python后端API接口...")
    print("=" * 50)
    
    tests = [
        test_health,
        test_random_feedback,
        test_mood_trend,
        test_submit_mood
    ]
    
    results = []
    for test in tests:
        results.append(test())
        print()
    
    success_count = sum(results)
    print(f"测试完成: {success_count}/{len(tests)} 个测试通过")
    
    if success_count == len(tests):
        print("✅ 所有API接口测试成功！Python后端已准备就绪。")
    else:
        print("❌ 部分测试失败，请检查后端服务是否正常运行。")