import textstat
import nltk                                                                                                                       #Python library used for working with human language text.

nltk.download('cmudict') 
nltk.download('punkt') 

_=nltk.corpus.cmudict.dict()

def readability_score_tool(text: str) -> float:
    """
    Returns Flesch Reading Ease score
    """
    return textstat.flesch_reading_ease(text) # type: ignore
