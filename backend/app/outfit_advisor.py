from typing import Dict, List
import json
import random

class OutfitAdvisor:
    def __init__(self):
        self.accessories_database = {
            'head': {
                'cute': ['蝴蝶结发夹', '花朵头饰', '可爱耳环', '毛绒头带', '彩色发圈'],
                'cool': ['金属链条', '朋克耳钉', '黑色头带', '皮质项圈', '银色饰品'],
                'elegant': ['珍珠耳环', '丝绸头巾', '简约发夹', '水晶头饰', '羽毛饰品'],
                'playful': ['彩虹头带', '卡通徽章', '闪光贴纸', '多彩发夹', '趣味帽子']
            },
            'body': {
                'cute': ['蕾丝围巾', '毛绒背心', '粉色腰带', '可爱胸针', '软质护腕'],
                'cool': ['皮质背心', '金属腰链', '黑色护臂', '朋克胸甲', '链条装饰'],
                'elegant': ['丝绸披肩', '简约腰带', '优雅胸针', '轻纱围巾', '精致手套'],
                'playful': ['彩色背心', '图案腰带', '卡通胸针', '多彩护腕', '趣味徽章']
            },
            'legs': {
                'cute': ['蕾丝袜套', '毛绒护腿', '粉色鞋套', '可爱脚链', '软质护膝'],
                'cool': ['皮质绑带', '金属护腿', '黑色靴套', '朋克脚链', '链条装饰'],
                'elegant': ['丝质袜套', '简约护腿', '优雅脚饰', '精致踝链', '轻盈鞋套'],
                'playful': ['彩色袜套', '图案护腿', '卡通鞋套', '多彩脚链', '趣味护膝']
            },
            'tail': {
                'cute': ['蝴蝶结尾饰', '花朵装饰', '毛绒尾套', '粉色尾环', '可爱尾链'],
                'cool': ['金属尾环', '朋克尾饰', '黑色尾套', '链条装饰', '银色尾环'],
                'elegant': ['丝带尾饰', '简约尾环', '优雅尾套', '珍珠装饰', '精致尾链'],
                'playful': ['彩虹尾饰', '卡通装饰', '多彩尾套', '闪光尾环', '趣味尾链']
            }
        }
        
        self.color_recommendations = {
            'red': ['白色', '黑色', '金色', '银色'],
            'blue': ['白色', '银色', '浅蓝', '深蓝'],
            'green': ['棕色', '米色', '金色', '白色'],
            'yellow': ['棕色', '黑色', '橙色', '红色'],
            'purple': ['银色', '白色', '粉色', '黑色'],
            'orange': ['棕色', '米色', '红色', '黄色'],
            'pink': ['白色', '银色', '紫色', '粉色'],
            'black': ['白色', '银色', '红色', '金色'],
            'white': ['任何颜色都搭配', '黑色', '蓝色', '红色'],
            'brown': ['米色', '橙色', '绿色', '金色'],
            'gray': ['白色', '黑色', '蓝色', '红色']
        }
        
        self.score_based_suggestions = {
            9.0: "完美级别！您的兽装设计非常出色，可以考虑参加专业比赛。",
            8.0: "优秀！您的设计很棒，只需要一些小细节的完善。",
            7.0: "良好！整体不错，可以通过配件和色彩调整来提升。",
            6.0: "中等水平，建议重新考虑色彩搭配和整体风格统一性。",
            5.0: "还有很大改进空间，建议学习更多设计原理。"
        }

    def get_suggestions(self, analysis_result: Dict) -> Dict:
        """根据分析结果生成搭配建议"""
        try:
            style = analysis_result.get('style_category', 'playful')
            colors = analysis_result.get('color_palette', [])
            score = analysis_result.get('overall_score', 5.0)
            
            # 生成配件建议
            accessory_suggestions = self._generate_accessory_suggestions(style)
            
            # 生成颜色建议
            color_suggestions = self._generate_color_suggestions(colors)
            
            # 获取评分建议
            score_feedback = self._get_score_feedback(score)
            
            # 生成具体改进建议
            improvement_tips = self._generate_improvement_tips(analysis_result)
            
            return {
                'accessories': accessory_suggestions,
                'colors': color_suggestions,
                'score_feedback': score_feedback,
                'improvement_tips': improvement_tips,
                'style_guide': self._get_style_guide(style)
            }
            
        except Exception as e:
            raise Exception(f"Failed to generate suggestions: {str(e)}")

    def get_suggestions_by_score(self, score: int) -> Dict:
        """根据评分获取建议"""
        score_float = float(score)
        
        # 找到最接近的评分等级
        closest_score = min(self.score_based_suggestions.keys(), 
                           key=lambda x: abs(x - score_float))
        
        return {
            'feedback': self.score_based_suggestions[closest_score],
            'general_tips': self._get_general_tips_by_score(score_float)
        }

    def _generate_accessory_suggestions(self, style: str) -> Dict:
        """生成配件建议"""
        suggestions = {}
        
        for body_part, style_accessories in self.accessories_database.items():
            if style in style_accessories:
                # 随机选择3-4个配件
                available_accessories = style_accessories[style]
                selected = random.sample(available_accessories, 
                                       min(4, len(available_accessories)))
                suggestions[body_part] = selected
            else:
                # 如果风格不存在，使用playful作为默认
                available_accessories = style_accessories.get('playful', [])
                selected = random.sample(available_accessories, 
                                       min(3, len(available_accessories)))
                suggestions[body_part] = selected
        
        return suggestions

    def _generate_color_suggestions(self, colors: List) -> Dict:
        """生成颜色搭配建议"""
        if not colors:
            return {
                'primary_colors': ['蓝色', '白色', '银色'],
                'accent_colors': ['金色', '黑色'],
                'avoid_colors': ['过于鲜艳的荧光色']
            }
        
        # 分析主要颜色
        color_names = []
        for color_rgb in colors[:3]:  # 只分析前3个主要颜色
            color_name = self._rgb_to_simple_color_name(color_rgb)
            color_names.append(color_name)
        
        # 生成搭配建议
        recommended_colors = []
        for color in color_names:
            if color in self.color_recommendations:
                recommended_colors.extend(self.color_recommendations[color][:2])
        
        # 去重并限制数量
        recommended_colors = list(set(recommended_colors))[:4]
        
        return {
            'current_colors': color_names,
            'recommended_colors': recommended_colors,
            'harmony_tips': [
                '使用相近色调创造和谐感',
                '添加一个对比色作为亮点',
                '保持整体色调的温度一致'
            ]
        }

    def _get_score_feedback(self, score: float) -> str:
        """获取评分反馈"""
        if score >= 9.0:
            return "卓越！您的兽装设计达到了专业水准，细节处理非常完美。"
        elif score >= 8.0:
            return "优秀！整体设计很棒，只需要微调一些细节就能达到完美。"
        elif score >= 7.0:
            return "良好！设计有亮点，通过一些配件和颜色调整可以更上一层楼。"
        elif score >= 6.0:
            return "中等！基础不错，但需要在色彩搭配和风格统一性上下功夫。"
        elif score >= 5.0:
            return "一般，还有很大的提升空间，建议重新考虑整体设计方案。"
        else:
            return "需要改进！建议学习基础的色彩理论和设计原则。"

    def _generate_improvement_tips(self, analysis_result: Dict) -> List[str]:
        """生成具体改进建议"""
        tips = []
        detailed_scores = analysis_result.get('detailed_scores', {})
        
        if detailed_scores.get('color_harmony', 10) < 7:
            tips.append("颜色搭配：尝试使用色轮上相邻或对比的颜色来增强和谐感")
        
        if detailed_scores.get('image_quality', 10) < 7:
            tips.append("拍摄质量：确保充足光线，避免模糊，使用稳定的相机支架")
        
        if detailed_scores.get('style_consistency', 10) < 7:
            tips.append("风格一致性：选择一个主要风格，确保所有元素都符合这个风格")
        
        if detailed_scores.get('proportions', 10) < 7:
            tips.append("比例构图：注意身体各部分的比例协调，头部不要过大或过小")
        
        # 添加通用建议
        tips.extend([
            "注意细节处理，如毛发纹理和接缝处理",
            "考虑添加个性化元素来体现角色特色",
            "保持整体设计的平衡感"
        ])
        
        return tips[:5]  # 限制建议数量

    def _get_style_guide(self, style: str) -> Dict:
        """获取风格指南"""
        style_guides = {
            'cute': {
                'description': '可爱风格强调温馨、甜美的感觉',
                'key_elements': ['圆润的线条', '温暖的色彩', '毛绒质感', '小巧的装饰'],
                'color_palette': ['粉色', '浅蓝', '米白', '薄荷绿'],
                'avoid': ['过于尖锐的线条', '暗沉的颜色', '粗糙的质感']
            },
            'cool': {
                'description': '酷炫风格追求帅气、神秘的氛围',
                'key_elements': ['angular设计', '金属质感', '对比色彩', '简洁线条'],
                'color_palette': ['黑色', '银色', '深蓝', '紫色'],
                'avoid': ['过于可爱的元素', '粉嫩色彩', '过多装饰']
            },
            'elegant': {
                'description': '优雅风格注重精致和高贵感',
                'key_elements': ['流畅线条', '高质感材料', '简约设计', '精致细节'],
                'color_palette': ['白色', '象牙白', '淡金', '浅灰'],
                'avoid': ['过于鲜艳的颜色', '粗糙质感', '复杂图案']
            },
            'playful': {
                'description': '活泼风格充满趣味和活力',
                'key_elements': ['鲜艳色彩', '动态设计', '有趣图案', '多样装饰'],
                'color_palette': ['彩虹色', '橙色', '绿色', '黄色'],
                'avoid': ['单调颜色', '过于严肃的设计', '缺乏变化']
            }
        }
        
        return style_guides.get(style, style_guides['playful'])

    def _get_general_tips_by_score(self, score: float) -> List[str]:
        """根据评分获取通用建议"""
        if score >= 8.0:
            return [
                "继续保持高水准的设计",
                "可以尝试更复杂的设计挑战",
                "考虑分享您的设计经验"
            ]
        elif score >= 6.0:
            return [
                "注重色彩搭配的和谐性",
                "提高制作工艺的精度",
                "学习专业的设计理论"
            ]
        else:
            return [
                "从基础设计原理开始学习",
                "多观察优秀的兽装作品",
                "循序渐进地提升技能"
            ]

    def _rgb_to_simple_color_name(self, rgb) -> str:
        """简化的RGB到颜色名称转换"""
        if isinstance(rgb, list) and len(rgb) >= 3:
            r, g, b = rgb[0], rgb[1], rgb[2]
        else:
            return 'gray'
        
        # 简化的颜色识别
        if r > 180 and g < 100 and b < 100:
            return 'red'
        elif r < 100 and g > 150 and b < 100:
            return 'green'
        elif r < 100 and g < 100 and b > 180:
            return 'blue'
        elif r > 180 and g > 180 and b < 100:
            return 'yellow'
        elif r > 150 and g < 100 and b > 150:
            return 'purple'
        elif r > 180 and g > 100 and b < 100:
            return 'orange'
        elif r > 180 and g > 150 and b > 150:
            return 'pink'
        elif r < 80 and g < 80 and b < 80:
            return 'black'
        elif r > 200 and g > 200 and b > 200:
            return 'white'
        elif 80 <= r <= 150 and 40 <= g <= 100 and 20 <= b <= 60:
            return 'brown'
        else:
            return 'gray'
