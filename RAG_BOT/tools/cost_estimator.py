def cost_estimator_tool(text: str, llm):
    """
    Estimates potential cost savings using the LLM.
    """
    prompt = f"Estimate potential annual cost savings for this automation idea:\n{text}"
    return llm.invoke(prompt).content

