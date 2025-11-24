def risk_assessment_tool(text: str) -> str:
    """
    Returns a dynamic list of potential risks based on the idea.
    """
    risks = [
        "- Technical integration issues",
        "- Data security and compliance",
        "- Change management resistance"
    ]
    
    text_lower = text.lower()
    if "ai" in text_lower or "machine learning" in text_lower:
        risks.append("- Model bias or unexpected AI behavior")
    if "customer" in text_lower:
        risks.append("- Customer data privacy concerns")
    if "financial" in text_lower or "invoice" in text_lower:
        risks.append("- Regulatory compliance for finance")
    
    return "Risks:\n" + "\n".join(risks)
