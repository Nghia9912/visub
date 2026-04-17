from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
from typing import List
from typing import List
from app.services.srt_parser import parse_and_group_srt
from app.services.translator import translate_subtitles
from app.services.lang_detector import detect_language
from app.services.context_extractor import extract_context_from_subs
import json

router = APIRouter()

@router.post("/translate/srt")
async def translate_srt(files: List[UploadFile] = File(...)):
    results = []
    
    for file in files:
        try:
            content = await file.read()
            srt_text = content.decode("utf-8")
            
            # 1. Parse SRT
            blocks = parse_and_group_srt(srt_text)
            
            # 2. Detect Language
            lang = detect_language(srt_text)
            
            # 3. Extract Context Graph
            graph = await extract_context_from_subs(blocks, lang)
            context_summary = graph.get_context_summary()
            registry = dict(graph.graph.nodes(data=True))
                
            # 4. Translate 
            translated_srt_content = await translate_subtitles(blocks, registry)
            
            results.append({
                "filename": file.filename,
                "srt": translated_srt_content,
                "lang": lang,
                "context": context_summary,
                "error": None
            })
        except Exception as e:
            results.append({
                "filename": file.filename,
                "error": str(e)
            })
            
    return JSONResponse(
        content={
            "results": results
        }
    )
