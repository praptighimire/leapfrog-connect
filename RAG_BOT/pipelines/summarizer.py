from langchain_openai import ChatOpenAI

def summarize_docs(docs, llm):
    """
    Summarize a list of documents using the LLM.
    """
    text = "\n".join([d.page_content for d in docs])
    sources = "\n".join([f"{i+1}. {d.metadata.get('source', 'N/A')}" for i, d in enumerate(docs)])

    prompt = f"""
You are a business analyst. Summarize the following information
about a business process automation idea. Include key points,
market trends, and notable metrics.

Information:
{text}
"""
    return llm.invoke(prompt).content
