from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(load_all_available_meta=True) # type: ignore
