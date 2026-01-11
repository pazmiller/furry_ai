"""
Flask Web Application - 兽装 Analysis Backend Server

This file serves as the entry point for the entire backend application, responsible for:
1. Setting up Flask server and cross-origin access
2. Handling file uploads and API requests
3. Calling AI analysis services
4. Returning JSON-formatted analysis results

Learning Points:
- Usage of Flask route decorators (@app.route)
- HTTP request handling (GET, POST)
- File upload and validation
- JSON response format
- Error handling and status codes
"""

# Import required libraries
from flask import Flask, request, jsonify  # Flask core: app, request, JSON response
from flask_cors import CORS                # Cross-Origin Resource Sharing for frontend calls
import os                                  # Operating system interface for file path operations
from werkzeug.utils import secure_filename # Secure filename handling to prevent path attacks
from app.gpt_analyzer import GPTFursuitAnalyzer      # Custom AI image analysis class
from app.gpt_outfit_advisor import GPTOutfitAdvisor  # Custom outfit suggestion class
from dotenv import load_dotenv            # Load environment variables (like API keys)
import json                               # JSON data processing

# Load environment variables from .env file (like GEMINI_API_KEY)
load_dotenv()

# Create Flask application instance
app = Flask(__name__)

# Enable Cross-Origin Resource Sharing, allowing frontend (usually on different port) to access backend API
CORS(app)

# ====== File Upload Configuration ======
# Define the folder name for storing uploaded files
UPLOAD_FOLDER = 'uploads'

# Define allowed file extensions set (using set for better lookup efficiency)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Set maximum file size limit (16MB = 16 * 1024 * 1024 bytes)
# This prevents users from uploading overly large files that could overload the server
MAX_FILE_SIZE = 16 * 1024 * 1024  

# Apply configuration to Flask app object
# These configurations will be used internally by Flask to validate uploaded files
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER      # Upload directory
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE  # File size limit

# Ensure uploads directory exists, create if it doesn't
# exist_ok=True means no error will be raised if directory already exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ====== Initialize AI Analyzers ======
# Create image analyzer instance - responsible for using Gemini AI to analyze 兽装 images
gpt_analyzer = GPTFursuitAnalyzer()

# Create outfit advisor instance - responsible for generating outfit suggestions based on analysis results
gpt_advisor = GPTOutfitAdvisor()

# ====== Test API Connection on Startup ======
print("Testing Gemini API connection...")
# Call analyzer's test method, returns connection status and error message
is_connected, error_msg = gpt_analyzer.test_api_connection()
if is_connected:
    print("✅ Gemini API connection successful")
else:
    print(f"❌ Gemini API connection failed: {error_msg}")

# ====== Helper Functions ======
def allowed_file(filename):

    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ====== API Route Definitions ======

@app.route('/api/health', methods=['GET'])
def health_check():
    """
    Functions:
        - Check if server is running normally
        - Verify if Gemini API key is configured
        - Test Gemini API connection status
    
    Returns:
        JSON object containing server status and API connection info
    """
    # Check if API key is configured
    api_key = os.getenv('GEMINI_API_KEY')
    api_key_status = "configured" if api_key else "missing"
    
    # Check API connection status
    is_connected, error_msg = gpt_analyzer.test_api_connection()
    
    return jsonify({
        'status': 'healthy', 
        'message': '兽装 Advisor API is running',
        'gemini_api_key': api_key_status,
        'gemini_connection': 'connected' if is_connected else f'failed: {error_msg}',
        'api_key_prefix': api_key[:15] + '...' if api_key else 'none'
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_fursuit():
    """
    兽装 image analysis API endpoint
    
    HTTP Method: POST
    Path: /api/analyze
    Request Data: multipart/form-data containing file named 'image'
    
    Functions:
        1. Receive uploaded image file
        2. 验证文件格式和大小
        3. 调用Gemini AI进行图片分析
        4. 生成搭配建议
        5. 返回完整的分析结果
    
    返回:
        成功: JSON对象包含analysis和suggestions字段
        失败: JSON对象包含error字段和相应的HTTP状态码
    
    学习要点:
        - request.files访问上传的文件
        - 文件验证和安全处理
        - try-except错误处理
        - HTTP状态码的使用（400, 500等）
        - 临时文件的创建和清理
    """
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # 将上传的文件保存到服务器
            file.save(file_path)
            
            try:
                print(f"正在分析文件: {file_path}")

                # 调用Gemini AI分析图片，返回评分和详细信息
                analysis_result = gpt_analyzer.analyze_image(file_path)
                    
                outfit_suggestions = gpt_advisor.get_suggestions(analysis_result) # 根据分析结果生成个性化的搭配建议
                os.remove(file_path) # 分析完成后删除临时文件，节省服务器存储空间
                
                print("✅ 分析完成")
                
                return jsonify({
                    'success': True,
                    'analysis': analysis_result,      # 图片分析结果（评分、颜色等）
                    'suggestions': outfit_suggestions  # 搭配建议（颜色、配饰等）
                })
                
            except Exception as e:
                print(f"分析过程中发生错误: {str(e)}")
                if os.path.exists(file_path):
                    os.remove(file_path)
                return jsonify({'error': f'Analysis failed: {str(e)}'}), 500
        else:
            return jsonify({'error': 'Invalid file type. Please upload PNG, JPG, JPEG, or GIF'}), 400
            
    except Exception as e:
        print(f"请求处理错误: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

# For testing 调试 purposes
@app.route('/api/suggestions/<int:score>', methods=['GET'])
def get_suggestions_by_score(score):
    try:
        # 创建基础分析结果用于生成建议
        basic_analysis = {
            "overall_score": score,
            "style_category": "通用风格",
            "dominant_colors": ["基础色"],
            "analysis_details": {
                "strengths": ["基础评分"],
                "weaknesses": ["待改进"]
            }
        }
        suggestions = gpt_advisor.get_suggestions(basic_analysis)
        return jsonify({
            'success': True,
            'suggestions': suggestions
        })
    except Exception as e:
        return jsonify({'error': f'Failed to get suggestions: {str(e)}'}), 500

if __name__ == '__main__':
    print(f"Gemini API密钥已加载 (前缀: {os.getenv('GEMINI_API_KEY', 'None')[:15]}...)")
    
    # 启动Flask开发服务器
    app.run(debug=True, host='0.0.0.0', port=5000)