def risk_assessment_tool(text: str, llm):
    """
    Identifies potential risks for an automation idea using the LLM.
    """
    prompt = f"List potential technical or operational risks for this automation idea:\n{text}"
    return llm.invoke(prompt).content
