from ddgs import DDGS
from datetime import datetime

def fetch_conferences():
    """Fetches upcoming Bioinformatics and AI conferences."""
    results = []
    current_year = datetime.now().year
    
    queries = [
        f"upcoming bioinformatics conference {current_year} OR {current_year+1}",
        f"top artificial intelligence machine learning conference {current_year}"
    ]
    
    try:
        with DDGS() as ddgs:
            for query in queries:
                for r in ddgs.text(query + " call for papers OR dates", max_results=3):
                    results.append({
                        "title": r.get("title", ""),
                        "url": r.get("href", ""),
                        "summary": r.get("body", "")[:150],
                        "source": f"Search: {query}"
                    })
    except Exception as e:
        print(f"Error fetching conferences: {e}")
        
    return results
