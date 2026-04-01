import feedparser

def fetch_rss_news():
    """Fetches recent news from Biorxiv and Arxiv."""
    feeds = {
        "Bioinformatics (Biorxiv)": "https://connect.biorxiv.org/biorxiv_xml.php?subject=bioinformatics",
        "AI/ML (Arxiv cs.AI)": "http://export.arxiv.org/rss/cs.AI"
    }
    
    results = []
    for source, url in feeds.items():
        try:
            feed = feedparser.parse(url)
            # Get top 5 recent entries
            for entry in feed.entries[:5]:
                results.append({
                    "title": entry.title,
                    "url": entry.link,
                    "summary": getattr(entry, "summary", "No summary available.")[:250] + "...",
                    "source": source
                })
        except Exception as e:
            print(f"Error fetching {source}: {e}")
            
    return results
