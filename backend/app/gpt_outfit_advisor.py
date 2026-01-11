"""
兽装搭配建议生成模块

这个模块负责根据图片分析结果生成个性化的搭配建议，包括：
1. 基于评分的专业点评
2. 具体的改进建议
3. 颜色搭配推荐
4. 配饰建议（头部、身体、腿部、尾巴）
5. 风格指导和拍摄技巧

学习要点：
- 类的设计和职责分离
- 字符串格式化和模板使用
- 复杂数据结构的处理
- 回退机制和默认值设计
"""

import json                                  # JSON数据处理
from typing import Dict, Any, List           # 类型提示
from google import genai                     # Google Gemini AI库
import os                                    # 操作系统接口
from dotenv import load_dotenv              # 环境变量加载

load_dotenv()

class GPTOutfitAdvisor:
    """
    兽装搭配建议生成器类
    
    这个类专门负责根据图片分析结果生成搭配建议。
    与GPTFursuitAnalyzer分离，遵循单一职责原则。
    
    学习要点：
    - 类的单一职责原则
    - 依赖注入的概念（传入分析结果）
    - 模板字符串的使用
    """
    
    def __init__(self):
        """
        初始化Gemini搭配建议生成器
        
        学习要点：
        - 构造函数的简洁性
        - 错误处理的一致性
        - 实例变量的初始化
        """
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            print("警告: 未找到GEMINI_API_KEY环境变量")
        self.client = genai.Client(api_key=api_key)
    
    def get_suggestions(self, analysis_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        根据分析结果生成搭配建议
        
        参数:
            analysis_result (Dict[str, Any]): 从GPTFursuitAnalyzer获得的分析结果
            
        返回:
            Dict[str, Any]: 包含搭配建议的字典
            
        学习要点：
        - 字符串模板和f-string的使用
        - 字典的get()方法和默认值
        - 嵌套字典的安全访问
        - 复杂提示词的构建
        """
        try:
            # ====== 构建个性化建议提示词 ======
            # 使用f-string将分析结果嵌入到提示词中
            # .get()方法提供默认值，防止KeyError
            prompt = f"""
根据以下兽装分析结果，请提供专业的搭配建议和改进意见：

分析结果：
- 总体评分：{analysis_result.get('overall_score', 0)}
- 风格类别：{analysis_result.get('fursuit_category', '未知')}
- 主要色系：{analysis_result.get('dominant_colors', [])}
- 优势：{analysis_result.get('analysis_details', {}).get('strengths', [])}
- 不足：{analysis_result.get('analysis_details', {}).get('weaknesses', [])}

请按照以下JSON格式返回建议：

{{
  "score_feedback": "基于评分的专业点评...",
  "improvement_tips": [
    "具体的改进建议1",
    "具体的改进建议2",
    "具体的改进建议3"
  ],
  "colors": {{
    "current_colors": ["当前主色调1", "当前主色调2"],
    "recommended_colors": ["推荐搭配色彩1", "推荐搭配色彩2", "推荐搭配色彩3"]
  }},
  "accessories": {{
    "head": ["头部配饰建议1", "头部配饰建议2"],
    "body": ["身体配饰建议1", "身体配饰建议2"],
    "legs": ["腿部配饰建议1", "腿部配饰建议2"],
    "tail": ["尾巴装饰建议1", "尾巴装饰建议2"]
  }},
  "style_guide": {{
    "description": "针对当前风格的详细指导说明",
    "key_elements": ["关键设计元素1", "关键设计元素2", "关键设计元素3"],
    "color_palette": ["风格推荐色彩1", "风格推荐色彩2", "风格推荐色彩3"]
  }},
  "photography_tips": [
    "拍摄建议1",
    "拍摄建议2",
    "拍摄建议3"
  ]
}}

请提供专业、实用、具体的建议，考虑兽装文化和美学标准。只返回JSON格式，不要其他文字。
"""

            # 调用Gemini API
            response = self.client.models.generate_content(
                model="gemini-2.5-flash-lite-preview-09-2025",
                contents=f"你是专业的兽装搭配顾问，拥有丰富的兽装设计和搭配经验。\n\n{prompt}"
            )
            
            # 解析响应
            content = response.text.strip()
            
            # 提取JSON部分
            if content.startswith('```json'):
                content = content[7:-3]
            elif content.startswith('```'):
                content = content[3:-3]
            
            suggestions = json.loads(content)
            return suggestions
            
        except Exception as e:
            print(f"Gemini建议生成错误: {e}")
            return self._get_fallback_suggestions(analysis_result)
    
    def _get_fallback_suggestions(self, analysis_result: Dict[str, Any]) -> Dict[str, Any]:
        """当GPT生成失败时的默认建议"""
        score = analysis_result.get('overall_score', 7.5)
        style = analysis_result.get('style_category', '现代风格')
        
        if score >= 8.5:
            feedback = "这是一套非常出色的兽装！制作工艺精良，整体设计和谐统一，展现了很高的艺术水准。"
        elif score >= 7.0:
            feedback = "整体表现良好的兽装作品，有一些亮点但也有改进空间。通过一些调整可以达到更好的效果。"
        else:
            feedback = "这套兽装有潜力，但需要在多个方面进行改进来提升整体质量和视觉效果。"
        
        return {
            "score_feedback": feedback,
            "improvement_tips": [
                "考虑优化色彩搭配的平衡性",
                "注意细节处理的精致程度", 
                "可以尝试添加一些个性化元素",
                "注意整体比例的协调性"
            ],
            "colors": {
                "current_colors": analysis_result.get('dominant_colors', ['主色调']),
                "recommended_colors": ["温暖橙色", "清新蓝色", "纯净白色", "深邃紫色"]
            },
            "accessories": {
                "head": ["可爱头饰", "耳朵装饰", "眼部装饰"],
                "body": ["胸前挂饰", "肩部装饰", "腰带配饰"],
                "legs": ["腿环装饰", "膝盖护具", "爪套装饰"],
                "tail": ["尾巴丝带", "尾部铃铛", "尾巴挂饰"]
            },
            "style_guide": {
                "description": f"基于{style}的设计理念，注重整体和谐与细节精致的平衡。",
                "key_elements": ["和谐色彩", "精致细节", "个性特色", "舒适材质"],
                "color_palette": ["主色调", "辅助色", "点缀色"]
            },
            "photography_tips": [
                "选择合适的光线环境",
                "注意背景的搭配",
                "展现兽装的最佳角度",
                "突出细节特色"
            ]
        }
