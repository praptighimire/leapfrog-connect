# from tools.tone_analyzer import tone_analyzer_tool
# from tools.readability_score import readability_score_tool
# from tools.fact_check import fact_check_tool

# FACT_CHECK_KEYWORDS=["true", "correct", "verify", "fact", "accurate", "check"]
# TONE_KEYWORDS=["polish", "rewrite", "professional", "casual", "polish", "tone"]
# READABILITY_KEYWORDS=["easy", "readable", "simplify", "clarity", "shorten", "understand"]

# def agent(user_input: str, content: str) -> str:
#     """
#     Smarter agent that selecs the appropriate tool based on user query.
#     """

#     user_input_lower=user_input.lower()

#     if any(word in user_input_lower for word in FACT_CHECK_KEYWORDS):
#         return fact_check_tool(content)

#     elif any(word in user_input_lower for word in TONE_KEYWORDS):
#         return tone_analyzer_tool(content)
#         return f"Suggested tone: {tone}"

#     elif any(word in user_input_lower for word in READABILITY_KEYWORDS):
#         score = readability_score_tool(content)
#         return f"Readability score: {score}"

#     else:
#         return "No matching tool found. Please ask differently."

#         if __name__=="__main__":
#             print(agent("Is this statement correct?", "Python is a programming language."))
#             print(agent("Rewrite this professionally","Please complete this report by monday"))
#             print(agent("Make this easier to understand", "This is a simple sentence. It should be easy to read."))
#             print(agent("Check the accuracy of this text", "There are 365 days in a year"))

from sentence_transformers import SentenceTransformer, util #util -> useful helper functions for comparing or working with embeddings
from tools.tone_analyzer import tone_analyzer_tool
from tools.readability_score import readability_score_tool
from tools.fact_check import fact_check_tool

#Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Define the semantic description of each tool
tool_intents = {
    "fact_check": "Check the factual correctness of a statement",
    "tone": "Rewrite text with a specific tone or style",
    "readability": "Make text easier to read or understand"
}

def choose_tool(user_input: str) -> str:
    """
    Chooses the most appropriate tool using semantic similarity.
    """
    input_vec = model.encode(user_input, convert_to_tensor=True) #Convert user input into an embedding/vector, tensor -> numbers organized in rows and columns (and deeper layers)
    best_tool = None
    best_score = -1

    #checks how similar the user's input is to each tool description.
    for tool, intent_desc in tool_intents.items():
        intent_vec = model.encode(intent_desc, convert_to_tensor=True)
        score = util.pytorch_cos_sim(input_vec, intent_vec).item()
        if score > best_score:
            best_score = score
            best_tool = tool

    return best_tool #type: ignore 

def agent(user_input: str, content: str) -> str:
    """
    Agent that dynamically selects the appropriate tool using semantic embeddings.
    """
    tool = choose_tool(user_input)

    if tool == "fact_check":
        return fact_check_tool(content)
    elif tool == "tone":
        tone = tone_analyzer_tool(content)
        return f"Suggested tone: {tone}"
    elif tool == "readability":
        score = readability_score_tool(content)
        return f"Readability score: {score:.2f}"
    else:
        return "Could not determine which tool to use."



# Example usage
if __name__ == "__main__":
    print(agent("Is this statement true?", "Python is a programming language."))
    print(agent("Rewrite this professionally", "Please complete this report by Monday"))
    print(agent("Make this easier to understand", "This is a complex sentence that may be hard for beginners."))
    print(agent("Check the accuracy of this text", "There are 365 days in a year."))
