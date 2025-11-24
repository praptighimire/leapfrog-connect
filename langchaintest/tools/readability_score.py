import textstat

import nltk

nltk.download('cmudict')
nltk.download('punkt')

#preload cmu dictionary
_=nltk.corpus.cmudict.dict()

def readability_score_tool(text: str) -> float:
    """
    Returns Flesch Reading Ease score
    """
    return textstat.flesch_reading_ease(text)
