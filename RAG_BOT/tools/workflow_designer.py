def workflow_designer_tool(text: str) -> str:
    """
    Suggests a dynamic workflow based on the automation idea.
    """
    workflow = [
        "1. Identify repetitive tasks",
        "2. Collect required inputs",
        "3. Design automation steps",
        "4. Test prototype",
        "5. Deploy & monitor"
    ]
    
    text_lower = text.lower()
    if "ai" in text_lower:
        workflow.insert(2, "3. Integrate AI/ML models where applicable")
    if "invoice" in text_lower or "billing" in text_lower:
        workflow.insert(3, "4. Ensure compliance with financial regulations") #insert is used since it shifts the other items (this dyanamically adapts the workflow without breaking original numbering.)
    
    return "Workflow:\n" + "\n".join(workflow)
