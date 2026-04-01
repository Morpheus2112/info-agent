import requests
from datetime import datetime, timedelta

def fetch_github_repos(topics=["bioinformatics", "machine-learning"], days_ago=7):
    """Fetches recent github repos matching topics."""
    date_since = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
    results = []
    
    for topic in topics:
        query = f"topic:{topic} stars:>200 pushed:>{date_since}"
        url = f"https://api.github.com/search/repositories?q={query}&sort=stars&order=desc"
        headers = {"Accept": "application/vnd.github.v3+json"}
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            items = data.get("items", [])[:5] # top 5 per topic
            
            for item in items:
                results.append({
                    "title": item["name"],
                    "url": item["html_url"],
                    "description": item["description"],
                    "stars": item["stargazers_count"],
                    "topic": topic
                })
        except Exception as e:
            print(f"Error fetching github topic {topic}: {e}")
            
    return results
