from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def summarize_docs(docs):
    """
    Summarize documents with headings, bullet points, and metrics.
    """
    text = "\n".join([d.page_content for d in docs])
    
    prompt = f"""
    You are an expert business analyst. Summarize the following information
    about a business process automation idea. Make the summary structured 
    with headings and bullet points. Include key metrics or numbers if mentioned.
    
    Information:
    {text}

    Return the summary in this format:

    ### Key Points
    - Bullet 1
    - Bullet 2
    - ...

    ### Market Trends
    - Trend 1
    - Trend 2
    - ...

    ### Notable Metrics
    - Metric 1
    - Metric 2
    - ...
    """
    return llm.invoke(prompt).content
