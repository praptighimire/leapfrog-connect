from langchain_openai import ChatOpenAI
from langchain_core.documents import Document
from pipelines.summarizer import summarize_docs
from pipelines.evaluator import evaluate_idea

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def retrieve_docs(idea_text):
    """
    Retrieve documents for the idea. 
    Currently returns dummy content if no real retriever is available.
    """
    return [
        Document(
            page_content=(
                f"Business process automation involves using technology "
                f"to streamline repetitive tasks, improve efficiency, "
                f"and reduce costs. Market trends show growing adoption "
                f"of AI-driven solutions. Similar systems include workflow "
                f"automation tools and RPA platforms."
            )
        )
    ]

def process_single_idea(idea_text):
    #Retrieve 
    docs = retrieve_docs(idea_text)

    #Summarize
    summary = summarize_docs(docs, llm)

    #Evaluate
    evaluation = evaluate_idea(idea_text, summary, llm)

    return evaluation

def process_multiple_ideas(ideas):
    results = {}
    for idea in ideas:
        results[idea] = process_single_idea(idea)
    return results

if __name__ == "__main__":
    ideas = [
        "Automate employee onboarding using AI",
        "Automate invoice processing",
    ]

    results = process_multiple_ideas(ideas)

    #Pretty print
    for idea, data in results.items():
        print(f"\n=== {idea} ===\n")
        print("### Analysis:")
        print(data["analysis"])
        print("\n### Cost:")
        print(data["cost"])
        print("\n### Risks:")
        print(data["risks"])
        print("\n### Workflow:")
        print(data["workflow"])
        print("\n" + "="*80)
