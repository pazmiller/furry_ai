# Fursuit Advisor - 兽装评分与搭配建议系统

一个基于AI的兽装照片评分和搭配建议平台，使用Flask后端和React前端构建。

## 功能特色

- 🎯 **AI智能评分**: 基于色彩和谐度、图像质量、风格一致性和比例构图的综合评分
- 🎨 **色彩分析**: 自动提取主要颜色并分析色彩搭配
- 💡 **个性化建议**: 根据分析结果提供具体的配件和搭配建议
- 🎭 **风格指导**: 识别兽装风格并提供专业指导
- 📱 **响应式设计**: 支持桌面和移动端访问

## 技术栈

### 后端
- Python 3.8+
- Flask - Web框架
- OpenCV - 图像处理
- scikit-learn - 机器学习
- Pillow - 图像操作
- NumPy - 数值计算

### 前端
- React 18 - UI框架
- TypeScript - 类型安全
- Tailwind CSS - 样式框架
- Lucide React - 图标库
- React Dropzone - 文件上传
- Axios - HTTP客户端

## 项目结构

```
furry_advise_ai/
├── backend/                 # Flask后端
│   ├── app/                # 应用模块
│   │   ├── __init__.py
│   │   ├── fursuit_analyzer.py  # 兽装分析模块
│   │   └── outfit_advisor.py    # 搭配建议模块
│   ├── uploads/            # 上传文件目录
│   ├── app.py             # 主应用文件
│   └── requirements.txt   # Python依赖
└── frontend/              # React前端
    ├── src/
    │   ├── components/    # React组件
    │   ├── services/      # API服务
    │   ├── types/        # TypeScript类型
    │   └── App.tsx       # 主应用组件
    ├── public/           # 静态资源
    └── package.json      # 前端依赖
```

## 安装和运行

### 后端设置

1. 进入后端目录：
```bash
cd backend
```

2. 创建虚拟环境：
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```

4. 运行Flask应用：
```bash
python app.py
```

后端将在 http://localhost:5000 启动

### 前端设置

1. 进入前端目录：
```bash
cd frontend
```

2. 安装依赖：
```bash
npm install
```

3. 启动开发服务器：
```bash
npm run dev
```

前端将在 http://localhost:5173启动

## API 文档

### 分析兽装照片
- **URL**: `/api/analyze`
- **方法**: POST
- **参数**: 
  - `image`: 图片文件 (multipart/form-data)
- **返回**: 分析结果和搭配建议

### 健康检查
- **URL**: `/api/health`
- **方法**: GET
- **返回**: 服务状态

### 根据评分获取建议
- **URL**: `/api/suggestions/{score}`
- **方法**: GET
- **返回**: 基于评分的建议

## 评分标准

系统从以下维度对兽装进行评分：

1. **色彩和谐度** (25%): 颜色搭配的协调性
2. **图像质量** (30%): 清晰度、曝光和对比度
3. **风格一致性** (25%): 设计元素的统一性
4. **比例构图** (20%): 身体比例和构图平衡

总分范围：0-10分
- 9-10分: 卓越
- 8-9分: 优秀
- 7-8分: 良好
- 6-7分: 中等
- 5-6分: 一般
- 0-5分: 需要改进

## 支持的风格

- **可爱风格**: 温馨甜美，圆润线条
- **酷炫风格**: 帅气神秘，angular设计
- **优雅风格**: 精致高贵，流畅线条
- **活泼风格**: 充满趣味，鲜艳色彩

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

