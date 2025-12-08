from transformers import pipeline

fact_checker = pipeline("text2text-generation", model="google/flan-t5-small")

def fact_check_tool(statement: str) -> str:
    """
    Fact-check a statement using HuggingFace small model.
    Returns a short response like 'True', 'False', or 'Unverified'.
    """
    prompt = f"Decide if the following statement is true or false. If unsure, say 'Unverified':\n{statement}"
    
    result = fact_checker(prompt, max_new_tokens=50)                                                                           #1 token = 0.7 words in english, 50 tokens =35-40 words in englisg, used to limit the response length
    
    return result[0]['generated_text']                                                                                          #takes the first item in the list-> takes the generated text string inside it-> sends this text back as the function’s output

