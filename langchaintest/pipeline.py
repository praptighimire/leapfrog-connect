from datasets import load_dataset
from concurrent.futures import ThreadPoolExecutor
from tools.tone_analyzer import tone_analyzer_tool
from tools.readability_score import readability_score_tool
from tools.fact_check import fact_check_tool

def analyze_source(text, dataset_name, index):
    """
    Analyze a single source sequentially:
    - Tone
    - Readability
    - Fact-check
    """
    return {
        "dataset": dataset_name,
        "index": index,
        "text": text,
        "tone": tone_analyzer_tool(text),
        "readability": readability_score_tool(text),
        "fact_check": fact_check_tool(text)
    }

def lcel_pipeline():
    """
    Loads 3 different sources from HuggingFace datasets,
    analyzes them in parallel, and generates a Markdown report.
    """
    #Load datasets
    news = load_dataset("ag_news", split="test[:3]")          # first 3 news articles
    social = load_dataset("tweet_eval", "sentiment", split="train[:3]")  # first 3 tweets
    blog = load_dataset("dbpedia_14", split="train[:3]")      # first 3 DBpedia abstracts

    #Extract text from datasets
    sources = []
    for i, item in enumerate(news):
        sources.append((item["text"], "AG News", i))
    for i, item in enumerate(social):
        sources.append((item["text"], "Tweet Eval", i))
    for i, item in enumerate(blog):
        sources.append((item["content"], "DBpedia", i))

    #Analyze sources in parallel
    results = []
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(lambda args: analyze_source(*args), sources))

    #Markdown report
    report = "# Content Audit Report\n\n"
    for i, res in enumerate(results, 1):
        report += f"-> Source {i} ({res['dataset']} - row {res['index']})\n"
        report += f"Original Text:\n{res['text']}\n\n"
        report += f"- Tone: {res['tone']}\n"
        report += f"- Readability: {res['readability']:.2f}\n"
        report += f"- Fact Check: {res['fact_check']}\n\n"

    #recommendations
    report += "- Final Recommendations\n"
    for res in results:
        if "Negative" in res['tone'] or "Formal" in res['tone']:
            report += f"- Source {res['index']} ({res['dataset']}): Consider rewriting for a more neutral/positive tone.\n"
        if res['readability'] < 60:
            report += f"- Source {res['index']} ({res['dataset']}): Improve readability (score < 60).\n"
        if res['fact_check'] == "Unverified":
            report += f"- Source {res['index']} ({res['dataset']}): Verify facts (currently unverified).\n"

    return report

if __name__ == "__main__":
    report = lcel_pipeline()
    print(report)
