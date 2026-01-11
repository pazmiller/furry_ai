#!/usr/bin/env python3
"""
测试Gemini图片分析功能
"""

import os
from app.gpt_analyzer import GPTFursuitAnalyzer
from dotenv import load_dotenv


load_dotenv()

def test_image_analysis():
    """测试图片分析功能"""
    print("=== Gemini图片分析测试 ===")
    
    # 初始化分析器
    try:
        analyzer = GPTFursuitAnalyzer()
        print("✅ 分析器初始化成功")
    except Exception as e:
        print(f"❌ 分析器初始化失败: {e}")
        return
    
    # 测试API连接
    print("\n1. 测试API连接...")
    is_connected, error_msg = analyzer.test_api_connection()
    if not is_connected:
        print(f"❌ API连接失败: {error_msg}")
        return
    
    # 检查是否有测试图片
    test_image_path = "uploads"
    if not os.path.exists(test_image_path):
        print(f"❌ 测试图片目录不存在: {test_image_path}")
        print("请先上传一张图片到uploads文件夹")
        return
    
    # 寻找测试图片
    image_files = []
    for file in os.listdir(test_image_path):
        if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif')):
            image_files.append(os.path.join(test_image_path, file))
    
    if not image_files:
        print("❌ 未找到测试图片")
        print("请在uploads文件夹中放入一张图片（支持PNG、JPG、JPEG、GIF）")
        return
    
    # 使用第一张图片进行测试
    test_image = image_files[0]
    print(f"\n2. 测试图片分析: {test_image}")
    
    try:
        result = analyzer.analyze_image(test_image)
        print("✅ 图片分析成功!")
        print(f"综合评分: {result.get('overall_score', 'N/A')}")
        print(f"风格类别: {result.get('style_category', 'N/A')}")
        print(f"主要颜色: {result.get('dominant_colors', 'N/A')}")
        
        # 显示详细评分
        detailed_scores = result.get('detailed_scores', {})
        if detailed_scores:
            print("\n详细评分:")
            for key, value in detailed_scores.items():
                print(f"  {key}: {value}")
        
        return True
        
    except Exception as e:
        print(f"❌ 图片分析失败: {e}")
        return False

if __name__ == "__main__":
    test_image_analysis()
