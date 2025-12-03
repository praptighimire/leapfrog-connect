from tools.cost_estimator import cost_estimator_tool
from tools.risk_assessment import risk_assessment_tool
from tools.workflow_designer import workflow_designer_tool

def evaluate_idea(idea, context_summary, llm):
    """
    Evaluate a single automation idea: cost, risk, workflow, and overall analysis.
    """
    idea_text = idea if isinstance(idea, str) else idea.get("input", str(idea))

    #tools
    cost = cost_estimator_tool(idea_text, llm)
    risks = risk_assessment_tool(idea_text, llm)
    workflow = workflow_designer_tool(idea_text, llm)

    #LLM prompt for overall analysis
    prompt = f"""
Automation Idea: {idea_text}

Context Summary:
{context_summary}

Generate a professional analysis including:
- Automation complexity score (1–10)
- Pros & Cons
- Market trends connections
- Suggested tools & technologies
"""
    analysis = llm.invoke(prompt).content

    return {
        "analysis": analysis,
        "cost": cost,
        "risks": risks,
        "workflow": workflow
    }
