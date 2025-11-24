from transformers import pipeline

fact_checker = pipeline("text2text-generation", model="google/flan-t5-small")

def fact_check_tool(statement: str) -> str:
    """
    Fact-check a statement using HuggingFace small model.
    Returns a short response like 'True', 'False', or 'Unverified'.
    """
    prompt = f"Decide if the following statement is true or false. If unsure, say 'Unverified':\n{statement}"
    
    result = fact_checker(prompt, max_new_tokens=50)
    
    return result[0]['generated_text']
