from langchain_openai import ChatOpenAI
from langchain_core.documents import Document
from pipelines.summarizer import summarize_docs
from pipelines.evaluator import evaluate_idea

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
def retrieve_docs(idea_text):
    """
    Retrieve documents for the idea.
    Here we simulate documents with dummy content and include a source URL.
    """
    return [
        Document(
            page_content=(
                f"Business process automation involves using technology "
                f"to streamline repetitive tasks, improve efficiency, "
                f"and reduce costs. Market trends show growing adoption "
                f"of AI-driven solutions. Similar systems include workflow "
                f"automation tools and RPA platforms."
            ),
            metadata={"source": "https://en.wikipedia.org/wiki/Business_process_automation"}
        )
    ]

def process_single_idea(idea_text):
    docs = retrieve_docs(idea_text)

    summary = summarize_docs(docs, llm)

    evaluation = evaluate_idea(idea_text, summary, llm)

    sources = [d.metadata.get("source", "N/A") for d in docs]
    evaluation["sources"] = sources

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
        print("\n### Sources:")
        for src in data["sources"]:
            print(f"- {src}")
        print("\n" + "="*80)
