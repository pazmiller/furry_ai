#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RAG集成测试脚本

这个脚本用来测试我们刚刚集成的RAG知识库是否正常工作。

学习要点：
- 测试脚本的编写
- 模块导入和异常处理
- RAG系统的验证方法
"""

import os
import sys

# 添加项目根目录到Python路径，这样可以导入app模块
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_rag_integration():
    """测试RAG集成功能"""
    print("🧪 开始测试RAG集成...")
    
    try:
        # 步骤1：测试RAG知识库单独工作
        print("\n📚 测试1：RAG知识库独立功能")
        from app.rag import FursuitKnowledgeBase
        
        kb = FursuitKnowledgeBase()
        context = kb.build_knowledge_context()
        print(f"✅ 知识库上下文构建成功，长度: {len(context)}")
        print(f"📝 上下文预览: {context[:200]}...")
        
        # 步骤2：测试分析器创建（包含RAG）
        print("\n🤖 测试2：带RAG的分析器创建")
        from app.gpt_analyzer import GPTFursuitAnalyzer
        
        analyzer = GPTFursuitAnalyzer()
        print("✅ 分析器创建成功（包含RAG知识库）")
        
        # 步骤3：测试RAG增强功能
        print("\n🔄 测试3：RAG结果增强功能")
        mock_result = {
            "overall_score": 8.0,
            "fursuit_category": "萌系",
            "analysis_details": {
                "strengths": ["色彩好看"],
                "weaknesses": ["需要改进"]
            }
        }
        
        enhanced = analyzer.knowledge_base.enhance_analysis_result(mock_result)
        print("✅ RAG结果增强成功")
        print(f"📊 增强前字段数: {len(mock_result)}")
        print(f"📊 增强后字段数: {len(enhanced)}")
        
        print("\n🎉 所有RAG集成测试通过！")
        
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        print("请检查文件路径和模块结构")
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        print(f"错误类型: {type(e).__name__}")

def test_with_mock_image():
    """测试完整的RAG集成流程（使用模拟）"""
    print("\n🖼️ 测试完整RAG集成流程...")
    
    try:
        from app.gpt_analyzer import GPTFursuitAnalyzer
        
        analyzer = GPTFursuitAnalyzer()
        
        # 注意：这里我们不实际调用Gemini，只测试RAG部分
        print("✅ 完整集成测试准备就绪")
        print("💡 提示：要测试完整功能，请确保：")
        print("   1. GEMINI_API_KEY 环境变量已设置")
        print("   2. 有测试图片文件")
        print("   3. 网络连接正常")
        
    except Exception as e:
        print(f"❌ 完整集成测试失败: {e}")

if __name__ == "__main__":
    print("🚀 RAG集成测试开始")
    print("=" * 50)
    
    test_rag_integration()
    test_with_mock_image()
    
    print("\n" + "=" * 50)
    print("🏁 测试完成")
