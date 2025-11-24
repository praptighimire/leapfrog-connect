from tools.tone_analyzer import tone_analyzer_tool
from tools.readability_score import readability_score_tool
from tools.fact_check import fact_check_tool

if __name__ == "__main__":
    sample_text = "Please complete the report by tomorrow. Regards!"
    sample_statement = "Python is a programming language."
    sample_paragraph = "This is a simple sentence. It should be easy to read."

    print("Tone Analyzer:", tone_analyzer_tool(sample_text))
    print("Readability Score:", readability_score_tool(sample_paragraph))
    print("Fact Check:", fact_check_tool(sample_statement))
