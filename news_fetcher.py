import asyncio
import feedparser
from typing import List, Dict
from news_sources import news_sources
from urllib.parse import urlparse
from datetime import datetime
from time import mktime

async def fetch_rss(url: str) -> List[Dict]:
    loop = asyncio.get_event_loop()
    try:
        feed = await loop.run_in_executor(None, feedparser.parse, url)
        if feed.get('bozo_exception'):
            print(f"Error parsing feed {url}: {feed.bozo_exception}")
            return []
        
        source_name = feed.feed.title if 'title' in feed.feed else urlparse(url).netloc
        
        return [{
            "title": entry.title,
            "link": entry.link,
            "thumbnail": entry.get('media_content', [{}])[0].get('url') if 'media_content' in entry else None,
            "source": source_name,
            "published": datetime.fromtimestamp(mktime(entry.published_parsed)) if hasattr(entry, 'published_parsed') else None
        } for entry in feed.entries[:5]]
    except Exception as e:
        print(f"Error fetching or parsing feed {url}: {str(e)}")
        return []

async def get_country_news(country_code: str) -> List[Dict]:
    if country_code not in news_sources:
        return []
    
    tasks = [fetch_rss(url) for url in news_sources[country_code]]
    results = await asyncio.gather(*tasks)
    all_news = [item for sublist in results for item in sublist]
    
    # Sort news by publication date, newest first
    return sorted(all_news, key=lambda x: x['published'] if x['published'] else datetime.min, reverse=True)