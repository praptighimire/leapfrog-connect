from textblob import TextBlob

def tone_analyzer_tool(text: str) -> str:
    """
    Detects tone based on sentiment polarity.
    Positive → Casual/Positive
    Negative → Formal/Negative
    Neutral → Neutral
    """
    polarity = TextBlob(text).sentiment.polarity  # type: ignore
    if polarity > 0.2:
        return "Casual/Positive"
    elif polarity < -0.2:
        return "Formal/Negative"
    else:
        return "Neutral"
