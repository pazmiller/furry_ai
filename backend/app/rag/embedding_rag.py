"""
Chroma RAG 系统 (纯 Gemini Embedding + 内存向量检索)
"""
import os
import math
from google import genai
from dotenv import load_dotenv
try:
    from .fursuit_knowledge import FursuitKnowledgeBase
except ImportError:
    from fursuit_knowledge import FursuitKnowledgeBase

load_dotenv()

class ChromaRAG:
    def __init__(self):
        self.kb = FursuitKnowledgeBase()
        self.client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
        self.documents = []
        self.embeddings = []
        self._load_data()

    def _get_embedding(self, text):
        try:
            result = self.client.models.embed_content(
                model="gemini-embedding-001",
                contents=text
            )
            return result.embeddings[0].values
        except Exception as e:
            print(f"Embedding error: {e}")
            return [0.0] * 768

    def _load_data(self):
        """加载数据并生成向量 - 细粒度切片"""
        raw_data = self.kb._load_knowledge_data()
        
        # 1. 加载兽装类型知识
        for category, info in raw_data.get("兽装类型", {}).items():
            # 整体描述
            text = f"兽装类型: {category}\n特征: {', '.join(info.get('特征', []))}\n评分标准: {', '.join(info.get('评分标准', []))}"
            self.documents.append(text)
            self.embeddings.append(self._get_embedding(text))
            
            # 单独的特征（细粒度，提高检索精度）
            for feature in info.get('特征', []):
                feature_text = f"{category}风格特征: {feature}"
                self.documents.append(feature_text)
                self.embeddings.append(self._get_embedding(feature_text))
        
        # 2. 加载通用评分指南
        if "通用评分指南" in raw_data:
            guide = raw_data["通用评分指南"]
            guide_text = f"评分指南: 范围{guide.get('评分范围', '1-10')}\n"
            guide_text += f"加分项: {', '.join(guide.get('通用加分项', []))}\n"
            guide_text += f"减分项: {', '.join(guide.get('通用减分项', []))}"
            self.documents.append(guide_text)
            self.embeddings.append(self._get_embedding(guide_text))
        
        print(f"✅ RAG 已加载 {len(self.documents)} 条知识")

    def _cosine_similarity(self, vec1, vec2):
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm_a = math.sqrt(sum(a * a for a in vec1))
        norm_b = math.sqrt(sum(b * b for b in vec2))
        return dot_product / (norm_a * norm_b) if norm_a and norm_b else 0.0

    def retrieve(self, query, top_k=3):
        """内存向量检索"""
        query_vec = self._get_embedding(query)
        scores = [(self._cosine_similarity(query_vec, doc_vec), doc) 
                  for doc_vec, doc in zip(self.embeddings, self.documents)]
        scores.sort(key=lambda x: x[0], reverse=True)
        return [doc for _, doc in scores[:top_k]]
    
    def build_dynamic_context(self, detected_category=None):
        query = detected_category if detected_category else "兽装评分标准"
        docs = self.retrieve(query)
        return "=== RAG参考知识 ===\n" + "\n---\n".join(docs)

    def enhance_analysis_result(self, result):
        return self.kb.enhance_analysis_result(result)

if __name__ == "__main__":
    rag = ChromaRAG()
    print(rag._get_embedding("萌系兽装"))