import google.generativeai as genai
from app.core import config

_CACHED_MODEL_NAME = None

def setup_gemini():
    """Cấu hình API Key cho Gemini SDK"""
    if config.GEMINI_API_KEY:
        genai.configure(api_key=config.GEMINI_API_KEY)

def get_auto_gemini_model():
    """Tự động quét và tìm kiếm model tốt nhất hỗ trợ generateContent từ tài khoản của bạn"""
    global _CACHED_MODEL_NAME
    
    if _CACHED_MODEL_NAME:
        return genai.GenerativeModel(_CACHED_MODEL_NAME)
        
    setup_gemini()
    models = list(genai.list_models())
    
    # Lọc ra các model hỗ trợ generateContent
    valid_models = [m.name for m in models if 'generateContent' in m.supported_generation_methods]
    
    if not valid_models:
        raise ValueError("Tài khoản (API Key) của bạn không có bất kỳ Model nào hỗ trợ sinh chữ (generateContent)!")
        
    # Ưu tiên tìm tên có chữ 'flash' để chạy nhanh
    for name in valid_models:
        if "1.5-flash" in name:
            _CACHED_MODEL_NAME = name
            return genai.GenerativeModel(name)
            
    for name in valid_models:
        if "flash" in name:
            _CACHED_MODEL_NAME = name
            return genai.GenerativeModel(name)

    # Nếu không thì lấy model đầu tiên có trong danh sách
    _CACHED_MODEL_NAME = valid_models[0]
    return genai.GenerativeModel(_CACHED_MODEL_NAME)
