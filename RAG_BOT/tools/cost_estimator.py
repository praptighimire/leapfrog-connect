def cost_estimator_tool(text: str) -> str:
    """
    Estimates potential cost savings based on the type of automation idea.
    """
    text_lower = text.lower() #for making it case insensitive
    
    if "invoice" in text_lower or "billing" in text_lower:
        return "Estimated annual cost savings: $15,000–$40,000"
    elif "employee onboarding" in text_lower:
        return "Estimated annual cost savings: $20,000–$50,000"
    elif "data entry" in text_lower:
        return "Estimated annual cost savings: $10,000–$30,000"
    elif "customer support" in text_lower:
        return "Estimated annual cost savings: $25,000–$60,000"
    else:
        return "Estimated cost savings: depends on process size and automation depth."
