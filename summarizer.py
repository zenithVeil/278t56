def summarize(text):
    """Summarizes input text by returning the first sentence."""
    if not text:
        raise ValueError("empty input")
    return text.split(".")[0] + "."
