import json
from app.services.memory_graph import MemoryGraph
from app.services.llm_client import setup_gemini, get_auto_gemini_model
from app.core import config

async def extract_context_from_subs(blocks: list, language: str) -> MemoryGraph:
    """
    Calls Gemini API to extract character context from subtitles.
    If API key is missing or fails, falls back to the mock logic.
    """
    graph = MemoryGraph()
    if not config.GEMINI_API_KEY:
        raise ValueError("Chưa cấu hình GEMINI_API_KEY. Vui lòng thêm vào file .env!")
        
    # Build text snippet for context, max approx 50 lines
    full_text = "\n".join([f"[{b['start']}] {b['text']}" for b in blocks[:50]]) 
    
    prompt = f"""
You are an expert NLP analyzing subtitles.
Language: {language}
Text:
{full_text}

Task: Identify characters and their relationships (like boss-employee, older brother-younger brother) based on context, pronouns, or honorifics.
Output in raw JSON format strictly matching:
{{
    "nodes": [
        {{"name": "Persona 1", "role": "role description"}}
    ],
    "edges": [
        {{"source": "Persona 1", "target": "Persona 2", "relation": "relationship type"}}
    ]
}}
Do not wrap JSON in markdown blocks. Just return the JSON string.
"""
    
    try:
        setup_gemini()
        model = get_auto_gemini_model()
        response = await model.generate_content_async(prompt)
                
        # Parse result
        result_text = response.text.replace("```json", "").replace("```", "").strip()
        data = json.loads(result_text)
        
        for node in data.get("nodes", []):
            graph.add_character(node["name"], {"role": node.get("role", "")})
            
        for edge in data.get("edges", []):
            graph.add_relation(edge["source"], edge["target"], edge.get("relation", ""))
            
    except Exception as e:
        print(f"Extraction LLM error: {e}")
        raise RuntimeError(f"Lỗi khi trích xuất Context qua API Gemini: {str(e)}")
        
    return graph


