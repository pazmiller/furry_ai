import os                                    # 操作系统接口
import json                                  # JSON数据处理
import time
import io
from typing import Dict, Any                 # 类型提示，提高代码可读性
from google import genai                     # Google Gemini AI库
from google.genai import types               # Gemini数据类型
from PIL import Image                        # Python图像处理库
from dotenv import load_dotenv              # 环境变量加载
from .rag import FursuitKnowledgeBase       # RAG知识库 ← 新添加
from .rag import ChromaRAG 
from functools import wraps

load_dotenv()

def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"⏱️ 函数 {func.__name__} 【*执行时间: {end - start:.2f} 秒*】")
        return result
    return wrapper


    
class GPTFursuitAnalyzer:
    """
    兽装图片分析器类
    
    这个类封装了所有与Gemini AI图片分析相关的功能。
    
    学习要点：
    - 类构造函数 __init__ 的使用
    - 实例变量 self.client 的创建和使用
    - 环境变量的安全获取和验证
    """
    
    def __init__(self):
        """
        初始化Gemini Vision分析器
        
        功能：
        1. 从环境变量获取API密钥
        2. 验证密钥是否存在
        3. 创建Gemini客户端实例
        
        学习要点：
        - 构造函数的定义和作用
        - 环境变量的获取 os.getenv()
        - 条件判断和错误提示
        - 实例变量的设置 self.client
        """
        # 从环境变量获取Gemini API密钥
        api_key = os.getenv('GEMINI_API_KEY')
        
        # 验证API密钥是否存在
        if not api_key:
            print("警告: 未找到GEMINI_API_KEY环境变量")
        else:
            # 显示密钥前缀用于确认（但不泄露完整密钥）
            print(f"Gemini API密钥已加载 (前缀: {api_key[:10]}...)")
        
        self.client = genai.Client(api_key=api_key)
        
        # 创建RAG知识库实例 ← 新添加
        self.knowledge_base = ChromaRAG()
    
    def test_api_connection(self):
        """
        测试Gemini API连接
        
        返回:
            tuple: (连接状态: bool, 错误信息: str|None)
        
        学习要点：
        - 方法的定义和文档字符串
        - try-except异常处理
        - 元组返回值的使用
        - API调用的基本模式
        """
        try:
            # 发送简单的测试请求到Gemini API
            response = self.client.models.generate_content(
                model="gemini-2.5-flash-lite-preview-09-2025",  # 使用最新的Gemini模型
                contents="Hello, test connection. Please reply briefly in Chinese."
            )
            print(response.text, "API连接测试成功")
            return True, None  # 连接成功，无错误
            
        except Exception as e:
            print(f"API连接测试失败: {e}")
            return False, str(e)  # 连接失败，返回错误信息
        
    def preprocess_image(self, image_path: str) -> str:
        """预处理图片以提高分析速度"""
        try:
            with Image.open(image_path) as img:
                # 转换为RGB（如果需要）
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # 如果图片太大，调整大小
                max_size = 1024
                if max(img.size) > max_size:
                    ratio = max_size / max(img.size)
                    new_size = (int(img.width * ratio), int(img.height * ratio))
                    img = img.resize(new_size, Image.Resampling.LANCZOS)
                
                # 保存处理后的图片
                processed_path = image_path.replace('.', '_processed.')
                img.save(processed_path, 'JPEG', quality=85)
                
            return processed_path
        except Exception as e:
            print(f"图片预处理失败: {e}")
            return image_path
        
    
    @timing_decorator
    def analyze_image(self, image_path: str) -> Dict[str, Any]:
        analysis_start_time = time.time()
        print(f"\n{'='*60}\n🎬 开始分析图片: {os.path.basename(image_path)}\n{'='*60}")
        
        if not os.path.exists(image_path):
            print(f"❌ 图片文件不存在: {image_path}")
            return self._get_fallback_result()
        valid_extensions = ['.png', '.jpg', '.jpeg', '.bmp', '.webp']
        if not any(image_path.lower().endswith(ext) for ext in valid_extensions):
            print(f"❌ 不支持的图片格式: {image_path}")
            return self._get_fallback_result()
        
        # 🚀 步骤1: 预处理图片
        step_start = time.time()
        processed_image_path = self.preprocess_image(image_path)
        print(f"📸 图片预处理完成 [耗时: {time.time() - step_start:.2f}秒]")
        
        # 🚀 步骤2: 快速预分析获取类型
        step_start = time.time()
        quick_analysis = self._quick_visual_analysis(processed_image_path)
        print(f"🔍 快速预分析完成 [耗时: {time.time() - step_start:.2f}秒]")
        
        # 🚀 步骤3: 提取检测到的类型
        step_start = time.time()
        detected_category = self._extract_category_from_analysis(quick_analysis)
        print(f"🎯 检测到类型: {detected_category} [耗时: {time.time() - step_start:.2f}秒]")
        
        # 🚀 步骤4: 基于检测类型构建RAG上下文
        step_start = time.time()
        context = self.knowledge_base.build_dynamic_context(detected_category)
        print(f"📚 构建针对性RAG上下文，长度: {len(context)} [耗时: {time.time() - step_start:.2f}秒]")
        
        # 
        
        enhanced_prompt = f'''
{context}

基于以上RAG知识库，评价这张兽装照片。

请返回以下JSON格式：
{{
    "fursuit_or_not": "是/不是",
    "fursuit_category": "萌系/美系/写实系/Kig/其他",
    "overall_score": 8.5,
    "cuteness_score": 8.0,
    "detailed_scores": {{
        "color_combination": 8.0,
        "image_composition": 9.0,
        "style_consistency": 8.5,
        "design": 7.5
    }},
    "color_palette": [[255, 120, 60], [100, 200, 255]],
    "dominant_colors": ["红色", "白色"],
    "analysis_details": {{
        "strengths": ["优点1", "优点2"],
        "weaknesses": ["可改进点"],
        "fur_quality": "毛发质量描述",
        "improvement_suggestions": ["建议1", "建议2"]
    }}
}}

⚠️ 类型判断规则（基于RAG知识）：
- 根据上方知识库中的特征描述判断类型
- 如有Toony特征且表情夸张 → 美系
- 如眼睛大且圆润似动漫 → 萌系
- 如接近真实动物 → 写实系

只返回JSON，不要其他文字。
'''
        try:
            # 🚀 步骤5: 执行详细分析
            step_start = time.time()
            with open(processed_image_path, "rb") as image_file:
                image_data = image_file.read()
                
            print("🤖 正在调用Gemini Vision进行详细分析...")
            response = self.client.models.generate_content(
                model="gemini-2.5-flash-lite-preview-09-2025",
                contents=[
                    types.Part.from_bytes(data=image_data, mime_type='image/jpeg'),
                    enhanced_prompt
                ]
            )
            
            print(f"✅ Gemini分析成功 [耗时: {time.time() - step_start:.2f}秒]")
            result = self._parse_analysis_result(response.text)
            
            # 🚀 步骤6: 双重确认类型识别
            step_start = time.time()
            if result.get("fursuit_or_not") == "是":
                detailed_category = result.get("fursuit_category", "")
                
                # 检查两次分析的类型是否一致
                should_verify = (
                    detected_category and  # 快速分析有结果
                    detected_category != detailed_category  # 但与详细分析结果不一致
                )
                
                if should_verify:
                    print(f"⚠️ 类型不一致需要验证：快速分析={detected_category}, 详细分析={detailed_category}")
                    verified_category = self._verify_category(
                        processed_image_path,
                        detected_category,
                        detailed_category
                    )
                    result["fursuit_category"] = verified_category
                    result["verification_note"] = "已通过双重验证"
                    print(f"✅ 验证完成，最终类型: {verified_category} [耗时: {time.time() - step_start:.2f}秒]")
                else:
                    print(f"✓ 类型识别一致: {detailed_category}")
            
            # 🚀 步骤7: RAG增强结果
            step_start = time.time()
            enhanced_result = self.knowledge_base.enhance_analysis_result(result)
            print(f"🔄 RAG知识库已增强分析结果 [耗时: {time.time() - step_start:.2f}秒]")
            
            total_time = time.time() - analysis_start_time
            print(f"\n{'='*60}\n✨ 分析完成！总耗时: {total_time:.2f}秒\n{'='*60}\n")
            
            return enhanced_result
            
        except Exception as e:
            print(f"❌ Gemini详细分析错误: {e}")
            return self._get_fallback_result()
        
        
        
    def _quick_visual_analysis(self, image_path: str) -> str:
        with open(image_path, "rb") as image_file:
            image_data = image_file.read()
            
        quick_prompt = '''
        快速分析这张照片的特征，回答格式简单，遵循以下格式：
        1：是否为兽装照片？是/不是/不确定
        2：风格类别：萌系/美系/写实系/Kig
        3：特征：
        - 头壳材质：[毛绒/硬质光滑]
        - 眼睛样式：[大眼/卡通眼/动物眼睛/人眼]
        - 口鼻结构：[长口鼻/短口鼻/真实动物口鼻]
        - 是否像动物：[卡通神话动物/真实动物比例/人类特征明显]
        '''
        response = self.client.models.generate_content(
            model="gemini-2.5-flash-lite-preview-09-2025",
            contents=[
                types.Part.from_bytes(
                    data=image_data,
                    mime_type='image/jpeg'
                ),
                quick_prompt
            ]
        )
        '''返回初步的gemini分析结果'''
        return response.text.strip()
    
    def _verify_category(
        self, 
        image_path: str, 
        quick_category: str, 
        detailed_category: str
    ) -> str:
        """当两次分析结果不一致或置信度低时，使用完整知识库进行验证"""
        
        # 构建包含所有类型的完整上下文
        all_categories = list(self.knowledge_base.kb.knowledge_data["兽装类型"].keys())
        full_context = self.knowledge_base.build_dynamic_context(None)  # 传 None 获取全部类型        
        verification_prompt = f'''
{full_context}

【重要任务：准确识别兽装类型】

初步分析识别为: {quick_category if quick_category else "无法确定"}
详细分析识别为: {detailed_category}

两次分析结果{'不一致' if quick_category != detailed_category else '需要确认'}，请基于以上完整的兽装知识，仔细观察图片特征，最终判断正确的类型。

类型判断要点：
- 萌系：大眼睛 + 圆润造型 + 卡通化 + 明亮色彩
- 美系：夸张表现力 + 美式卡通风格 + 流畅线条
- 写实系：真实动物比例 + 准确解剖 + 自然毛发
- Kig：面具特征 + 光滑表面 + 人造感

请只返回最终类型，格式：萌系/美系/写实系/Kig
'''

        try:
            with open(image_path, "rb") as image_file:
                image_data = image_file.read()
            
            print("🔄 进行类型验证...")
            response = self.client.models.generate_content(
                model="gemini-2.5-flash-preview-09-2025",
                contents=[
                    types.Part.from_bytes(data=image_data, mime_type='image/jpeg'),
                    verification_prompt
                ]
            )
            
            # 提取验证结果
            verified_text = response.text.strip()
            for category in ["萌系", "美系", "写实系", "Kig"]:
                if category in verified_text:
                    return category
            
            # 如果无法提取，返回详细分析的结果（更可靠）
            print(f"⚠️ 验证结果无法解析，使用详细分析结果: {detailed_category}")
            return detailed_category
            
        except Exception as e:
            print(f"❌ 验证失败: {e}，使用详细分析结果")
            return detailed_category
    
    def _extract_category_from_analysis(self, analysis_text: str) -> str:
        """从快速分析结果中提取兽装类型"""
        analysis_lower = analysis_text.lower()
        
        # 按优先级检查类型关键词
        if any(word in analysis_lower for word in ["萌系", "萌", "可爱", "卡通", "anime"]):
            return "萌系"
        elif any(word in analysis_lower for word in ["美系", "toony", "美式", "夸张"]):
            return "美系"
        elif any(word in analysis_lower for word in ["写实系", "写实", "真实", "realistic", "动物"]):
            return "写实系"
        elif any(word in analysis_lower for word in ["kig", "kigurumi"]):
            return "Kig"
        else:
            print("⚠️ 未能确定兽装类型，使用默认类别 '其他'")
            return None
    
    def _parse_analysis_result(self, response_text: str) -> Dict[str, Any]:
        """解析Gemini返回的JSON结果"""
        try:
            # 清理响应文本
            cleaned_text = response_text.strip()
            
            # 如果有markdown代码块标记，去除它们
            if cleaned_text.startswith('```json'):
                cleaned_text = cleaned_text[7:]
            if cleaned_text.startswith('```'):
                cleaned_text = cleaned_text[3:]
            if cleaned_text.endswith('```'):
                cleaned_text = cleaned_text[:-3]
            
            # 找到JSON部分
            if '{' in cleaned_text:
                start = cleaned_text.find('{')
                end = cleaned_text.rfind('}') + 1
                cleaned_text = cleaned_text[start:end]
            
            # 尝试解析JSON
            result = json.loads(cleaned_text)
            print(f"✅ JSON解析成功，结果包含 {len(result)} 个字段")
            
            return result
            
        except json.JSONDecodeError as e:
            print(f"❌ JSON解析失败: {e}")
            print(f"原始响应前200字符: {response_text[:200]}...")
            return self._get_fallback_result()
        except Exception as e:
            print(f"❌ 解析错误: {e}")
            return self._get_fallback_result()
    
    def _get_fallback_result(self) -> Dict[str, Any]:
        """当Gemini分析失败时返回的默认结果"""
        return {
            "fursuit_or_not": "不确定",
            "fursuit_category": "其他",
            "overall_score": 0.0,
            "cuteness_score": 0.0,
            "detailed_scores": {
                "color_combination": 7.0,
                "image_composition": 7.5,
                "style_consistency": 7.0,
                "design": 6.5
            },
            "color_palette": [[255, 120, 60], [100, 150, 200], [255, 255, 255]],
            "dominant_colors": ["橙色", "蓝色", "白色"],
            "analysis_details": {
                "strengths": ["基本结构完整"],
                "weaknesses": ["Gemini API连接问题，无法获取真实分析"],
                "fur_quality": "请检查网络连接后重试"
            }
        }
