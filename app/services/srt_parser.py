import pysrt

def parse_and_group_srt(srt_string: str):
    """
    Reads an SRT string and groups the subtitles.
    For Phase 1 MVP, we extract the texts to be sent to the translator.
    A more advanced version would use NLP to group broken sentences together.
    """
    subs = pysrt.from_string(srt_string)
    blocks = []
    for sub in subs:
        blocks.append({
            "index": sub.index,
            "start": str(sub.start),
            "end": str(sub.end),
            "text": sub.text,
            "sub_obj": sub
        })
    return blocks
