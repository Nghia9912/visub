import asyncio
from app.services.srt_parser import parse_and_group_srt
from app.services.lang_detector import detect_language
from app.services.context_extractor import extract_context_from_subs
from app.services.translator import translate_subtitles

async def test(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    blocks = parse_and_group_srt(content)
    lang = detect_language(content)
    graph = await extract_context_from_subs(blocks, lang)
    
    registry = dict(graph.graph.nodes(data=True))
    translated = await translate_subtitles(blocks, registry)
    print(f"\n--- Output cho {file_path} (Lang: {lang}) ---")
    print("Graph:", graph.get_context_summary())
    print("Kết quả dịch:")
    print(translated)

async def main():
    print("Test file tiếng Anh")
    await test('test.srt')

if __name__ == "__main__":
    asyncio.run(main())
