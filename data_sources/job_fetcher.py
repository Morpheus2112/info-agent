import feedparser
from ddgs import DDGS

def fetch_jobs():
    """Fetches recent jobs related to Bioinformatics and AI in Switzerland and Beijing."""
    results = []
    
    queries = [
        "bioinformatics OR AI job (Switzerland OR Geneva OR Zurich)",
        "bioinformatics OR AI job Beijing apply"
    ]
    
    try:
        with DDGS() as ddgs:
            for query in queries:
                for r in ddgs.text(query + " site:nature.com/naturecareers OR site:linkedin.com/jobs", max_results=3):
                    results.append({
                        "title": r.get("title", ""),
                        "url": r.get("href", ""),
                        "summary": r.get("body", "")[:150],
                        "source": f"Search: {query}"
                    })
    except Exception as e:
        print(f"Error fetching jobs: {e}")
        
    return results
