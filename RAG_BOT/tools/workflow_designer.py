def workflow_designer_tool(text: str, llm):
    """
    Suggests a workflow for the automation idea using the LLM.
    """
    prompt = f"Suggest a step-by-step automation workflow for this idea:\n{text}"
    return llm.invoke(prompt).content
