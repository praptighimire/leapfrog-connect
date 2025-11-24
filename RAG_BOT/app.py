from langchain_core.runnables import RunnableSequence, RunnableParallel
from pipelines.retrieval import retriever
from pipelines.summarizer import summarize_docs
from pipelines.evaluator import evaluate_idea
from langchain_core.documents import Document  

def process_single_idea(idea):
    #Ensure idea is string
    idea_text = idea if isinstance(idea, str) else idea.get("input", str(idea))

    #Retrieve documents from Wikipedia
    docs = retriever.load(f"{idea_text} business process automation")

    #Extract source titles
    source_pages = []
    for doc in docs:
        if hasattr(doc, "metadata") and "source" in doc.metadata:
            source_pages.append(doc.metadata["source"])

    #incase wikipedia returns nothing(fallback dummy docs)
    if not docs:
        docs = [
            Document(
                page_content=(
                    "Business process automation involves using technology "
                    "to streamline repetitive tasks, improve efficiency, "
                    "and reduce costs. Market trends indicate growing adoption "
                    "of AI-driven solutions. Similar systems include workflow "
                    "automation tools and RPA platforms."
                ),
                metadata={"source": "Dummy content – not from Wikipedia"}
            )
        ]
        source_pages = ["Dummy content – not from Wikipedia"]

    #Summarize
    summary = summarize_docs(docs)

    #Evaluate 
    evaluation = evaluate_idea(idea_text, summary)

    #Include the source pages in the result(optional)
    evaluation["wikipedia_sources"] = source_pages
    return evaluation

def process_multiple_ideas(ideas):
    parallel_tasks = {
        idea: (lambda x=idea: process_single_idea(x)) #builds a dictionary of parallel tasks
        for idea in ideas
    }
    return RunnableParallel(**parallel_tasks).invoke({})

if __name__ == "__main__":
    ideas = [
        "Automate employee onboarding using AI",
        "Automate invoice processing",
    ]

    result = process_multiple_ideas(ideas)

    #Pretty print 
    for idea, data in result.items():
        print(f"\n=== {idea} ===\n")
        print("### Wikipedia Sources:")
        for src in data.get("wikipedia_sources", []):
            print(f"- {src}")
        print("\n### Analysis:")
        print(data["analysis"])
        print("\n### Cost:")
        print(data["cost"])
        print("\n### Risks:")
        print(data["risks"])
        print("\n### Workflow:")
        print(data["workflow"])
        print("\n" + "="*80)
