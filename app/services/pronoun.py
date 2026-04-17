def setup_characters(characters_json: dict) -> dict:
    """
    Parses and returns a character registry.
    If empty, returns a default mock registry for testing.
    """
    if not characters_json:
        # Default mock registry to prove context injection
        return {
            "John": {"role": "anh trai", "gender": "male"},
            "Mary": {"role": "em gái", "gender": "female"},
            "Boss": {"role": "sếp", "gender": "male"}
        }
    return characters_json
