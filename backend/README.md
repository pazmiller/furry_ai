# 后端启动指南

## 环境配置

1. **安装Python依赖**
```bash
cd backend
pip install -r requirements.txt
```

2. **配置环境变量**
```bash
# 复制环境变量模板

# 编辑 .env 文件，添加你的OpenAI API密钥
OPENAI_API_KEY=your_actual_openai_api_key_here
```

## 获取OpenAI API密钥

1. 访问 [OpenAI Platform](https://platform.openai.com/)
2. 注册/登录账户
3. 进入 API Keys 页面
4. 创建新的API密钥
5. 将密钥复制到 `.env` 文件中

## 启动后端

```bash
# 方法1：直接运行
python app.py

# 方法2：使用批处理文件
..\start-backend.bat

# 方法3：Flask命令
flask run --host=0.0.0.0 --port=5000 --debug
```

## API测试

启动后可以访问：
- 健康检查：http://localhost:5000/api/health
- 分析接口：POST http://localhost:5000/api/analyze

## 功能特性

- ✅ 使用GPT-4 Vision分析兽装照片
- ✅ 智能评分系统 (1-10分)
- ✅ 专业搭配建议
- ✅ 色彩分析
- ✅ 风格识别
- ✅ 改进建议
- ✅ 配件推荐

## 注意事项

1. 需要有效的OpenAI API密钥
2. 确保网络连接正常
3. 支持的图片格式：PNG, JPG, JPEG, GIF
4. 最大文件大小：16MB
