import textstat

import nltk # Python library used for working with human language text.

nltk.download('cmudict') #A dictionary that maps words -> phonetic pronunciation. Helps for syllable counting, which is required for readability formulas
nltk.download('punkt') #Sentence tokenizer (splits text into sentences)

#preload cmu dictionary
_=nltk.corpus.cmudict.dict()

def readability_score_tool(text: str) -> float:
    """
    Returns Flesch Reading Ease score
    """
    return textstat.flesch_reading_ease(text) # type: ignore
