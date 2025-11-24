from tools.tone_analyzer import tone_analyzer_tool
from tools.readability_score import readability_score_tool
from tools.fact_check import fact_check_tool

FACT_CHECK_KEYWORDS=["true", "correct", "verify", "fact", "accurate", "check"]
TONE_KEYWORDS=["polish", "rewrite", "professional", "casual", "polish", "tone"]
READABILITY_KEYWORDS=["easy", "readable", "simplify", "clarity", "shorten", "understand"]

def agent(user_input: str, content: str) -> str:
    """
    Smarter agent that selecs the appropriate tool based on user query.
    """

    user_input_lower=user_input.lower()

    if any(word in user_input_lower for word in FACT_CHECK_KEYWORDS):
        return fact_check_tool(content)

    elif any(word in user_input_lower for word in TONE_KEYWORDS):
        return tone_analyzer_tool(content)
        return f"Suggested tone: {tone}"

    elif any(word in user_input_lower for word in READABILITY_KEYWORDS):
        score = readability_score_tool(content)
        return f"Readability score: {score}"

    else:
        return "No matching tool found. Please ask differently."

        if __name__=="__main__":
            print(agent("Is this statement correct?", "Python is a programming language."))
            print(agent("Rewrite this professionally","Please complete this report by monday"))
            print(agent("Make this easier to understand", "This is a simple sentence. It should be easy to read."))
            print(agent("Check the accuracy of this text", "There are 365 days in a year"))

