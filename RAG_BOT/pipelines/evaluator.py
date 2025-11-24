from tools.cost_estimator import cost_estimator_tool
from tools.risk_assessment import risk_assessment_tool
from tools.workflow_designer import workflow_designer_tool
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def evaluate_idea(idea, context_summary):
    """
    Evaluate a single automation idea with cost, risk, workflow, and LLM analysis.
    Safely handles idea input (string or dict).
    """
    #Ensure idea is string
    idea_text = idea if isinstance(idea, str) else idea.get("input", str(idea))

    #Tools
    cost = cost_estimator_tool(idea_text)
    risks = risk_assessment_tool(idea_text)
    workflow = workflow_designer_tool(idea_text)

    #LLM prompt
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
