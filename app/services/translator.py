import pysrt
import json
from app.services.llm_client import setup_gemini, get_auto_gemini_model
from app.core import config

async def translate_subtitles(blocks: list, registry: dict) -> str:
    """
    Translates subtitles into Vietnamese using Gemini API.
    """
    if not config.GEMINI_API_KEY:
        raise ValueError("Chưa cấu hình GEMINI_API_KEY ở file .env!")
        
    lines_to_translate = []
    for b in blocks:
        clean_text = b['text'].replace('\n', ' ').replace('\r', '')
        lines_to_translate.append(f"{b['index']}:: {clean_text}")
        
    text_payload = "\n".join(lines_to_translate)
    context_payload = json.dumps(registry, ensure_ascii=False)
    
    prompt = f"""
You are an expert movie translator. Translate the following subtitles into Vietnamese.
CRITICAL: Use the Context Dictionary to determine the correct pronouns and tone.
Context Dictionary:
{context_payload}

Subtitles to translate:
{text_payload}

Format requirements:
Return ONLY the translated subtitles line by line in the EXACT format `Index:: TranslatedText`. 
Do not include any other text or markdown.
"""

    try:
        setup_gemini()
        model = get_auto_gemini_model()
        response = await model.generate_content_async(prompt)
                
        translated_lines = response.text.strip().split("\n")
        
        # Parse translated lines back into srt
        new_subs = pysrt.SubRipFile()
        trans_dict = {}
        for line in translated_lines:
            if "::" in line:
                idx, text = line.split("::", 1)
                trans_dict[str(idx).strip()] = text.strip()
                
        for b in blocks:
            idx_str = str(b['index'])
            sub = b["sub_obj"]
            sub.text = trans_dict.get(idx_str, b['text']) 
            new_subs.append(sub)
            
        return "\n\n".join(str(sub) for sub in new_subs)
        
    except Exception as e:
        print(f"Translation LLM error: {e}")
        raise RuntimeError(f"Lỗi khi dịch chữ qua API Gemini: {str(e)}")


