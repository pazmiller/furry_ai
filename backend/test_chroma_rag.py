#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试 Chroma RAG 系统（使用 Gemini Embedding）
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.app.rag.embedding_rag import ChromaRAG
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_initialization():
    """测试初始化"""
    print("=" * 60)
    print("🧪 测试1: RAG 系统初始化")
    print("=" * 60)
    
    try:
        rag = ChromaRAG()
        
        # 显示统计信息
        stats = rag.get_stats()
        print(f"\n📊 知识库统计:")
        print(f"  总文档数: {stats['total_documents']}")
        print(f"  各类别文档数:")
        for cat, count in stats['by_category'].items():
            print(f"    - {cat}: {count}")
        print(f"  Embedding 模型: {stats['embedding_model']}")
        
        print("\n✅ 初始化成功\n")
        return rag
    except Exception as e:
        print(f"❌ 初始化失败: {e}\n")
        import traceback
        traceback.print_exc()
        return None

def test_retrieval(rag: ChromaRAG):
    """测试知识检索"""
    print("=" * 60)
    print("🧪 测试2: 语义检索测试")
    print("=" * 60)
    
    test_queries = [
        ("萌系兽装有什么特征？", None),
        ("写实系兽装的评分标准", "写实系"),
        ("美系和萌系的区别", None),
        ("Kig 类型的特点", "Kig"),
        ("如何评价一个兽装的可爱度？", None)
    ]
    
    for query, filter_cat in test_queries:
        print(f"\n📝 查询: {query}")
        if filter_cat:
            print(f"   过滤类别: {filter_cat}")
        
        results = rag.retrieve_relevant_knowledge(
            query=query,
            top_k=2,
            filter_category=filter_cat
        )
        
        for i, result in enumerate(results, 1):
            print(f"\n  ✅ 结果 {i}:")
            print(f"     相关度: {result['score']:.3f}")
            print(f"     类型: {result['metadata'].get('category', 'N/A')}")
            print(f"     预览: {result['text'][:100].strip()}...")

def test_context_building(rag: ChromaRAG):
    """测试上下文构建"""
    print("\n" + "=" * 60)
    print("🧪 测试3: 动态上下文构建")
    print("=" * 60)
    
    # 测试1: 针对性上下文
    print("\n📌 场景1: 检测到萌系")
    context1 = rag.build_dynamic_context(detected_category="萌系")
    print(f"  上下文长度: {len(context1)} 字符")
    print(f"  包含'萌系': {'✅' if '萌系' in context1 else '❌'}")
    print(f"  包含'大眼睛': {'✅' if '大眼睛' in context1 else '❌'}")
    
    # 测试2: 广泛上下文
    print("\n📌 场景2: 未检测到类型（广泛检索）")
    context2 = rag.build_dynamic_context(detected_category=None)
    print(f"  上下文长度: {len(context2)} 字符")
    contains_all = all(cat in context2 for cat in ['萌系', '美系', '写实系'])
    print(f"  包含多种类型: {'✅' if contains_all else '❌'}")

def test_enhancement(rag: ChromaRAG):
    """测试结果增强"""
    print("\n" + "=" * 60)
    print("🧪 测试4: 分析结果增强")
    print("=" * 60)
    
    # 模拟分析结果
    mock_result = {
        "fursuit_or_not": "是",
        "fursuit_category": "萌系",
        "overall_score": 0.0,
        "cuteness_score": 8.5,
        "detailed_scores": {
            "color_combination": 8.0,
            "image_composition": 9.0,
            "style_consistency": 8.5,
            "design": 7.5
        },
        "analysis_details": {}
    }
    
    print("📊 原始结果:")
    print(f"  overall_score: {mock_result['overall_score']}")
    print(f"  cuteness_score: {mock_result['cuteness_score']}")
    
    enhanced = rag.enhance_analysis_result(mock_result)
    
    print("\n📊 增强后结果:")
    print(f"  overall_score: {enhanced['overall_score']} (重新计算)")
    
    if 'style_explanation' in enhanced.get('analysis_details', {}):
        print(f"  风格解释: {enhanced['analysis_details']['style_explanation']}")
        print("  ✅ 已添加风格解释")
    
    if 'scoring_basis' in enhanced.get('analysis_details', {}):
        print(f"  评分依据: {len(enhanced['analysis_details']['scoring_basis'])} 条")
        print("  ✅ 已添加评分依据")

def test_add_knowledge(rag: ChromaRAG):
    """测试添加新知识"""
    print("\n" + "=" * 60)
    print("🧪 测试5: 动态添加知识")
    print("=" * 60)
    
    new_knowledge = """
萌系兽装的进阶技巧：
- 眼睛大小应该占脸部的1/3到1/2
- 使用柔和的渐变色彩会更加温馨
- 腿部比例建议与身体比例为1:1.5
- 毛发蓬松度是关键，建议使用高质量人造毛
"""
    
    print("📝 添加新知识到萌系类别...")
    rag.add_knowledge(
        content=new_knowledge,
        category="萌系",
        metadata={"type": "advanced_tips", "source": "test"}
    )
    
    # 验证新知识
    print("\n🔍 验证新知识检索:")
    results = rag.retrieve_relevant_knowledge(
        query="萌系兽装的腿部比例建议",
        top_k=2,
        filter_category="萌系"
    )
    
    found = False
    for result in results:
        if "腿部比例" in result["text"] or "1:1.5" in result["text"]:
            print("  ✅ 新知识已成功添加并可检索")
            print(f"  相关度: {result['score']:.3f}")
            found = True
            break
    
    if not found:
        print("  ⚠️ 新知识可能未被检索到")
    
    # 显示更新后的统计
    stats = rag.get_stats()
    print(f"\n📊 更新后的知识库:")
    print(f"  总文档数: {stats['total_documents']}")

if __name__ == "__main__":
    print("\n🚀 Chroma RAG 系统测试（Gemini Embedding）")
    print("=" * 60)
    
    # 检查环境变量
    if not os.getenv('GEMINI_API_KEY'):
        print("❌ 错误: GEMINI_API_KEY 环境变量未设置")
        print("请在 .env 文件中设置 GEMINI_API_KEY")
        exit(1)
    
    # 测试1: 初始化
    rag = test_initialization()
    if not rag:
        print("❌ 初始化失败，终止测试")
        exit(1)
    
    # 测试2: 检索
    test_retrieval(rag)
    
    # 测试3: 上下文构建
    test_context_building(rag)
    
    # 测试4: 结果增强
    test_enhancement(rag)
    
    # 测试5: 添加知识
    test_add_knowledge(rag)
    
    print("\n" + "=" * 60)
    print("🏁 所有测试完成")
    print("=" * 60)
