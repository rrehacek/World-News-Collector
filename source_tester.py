import requests
from news_sources import news_sources

def check_rss_feed(url):
    try:
        response = requests.get(url, timeout=2)
        if response.status_code == 200 and "xml" in response.headers["Content-Type"]:
            return "Valid"
        else:
            return "Invalid or Unavailable"
    except requests.RequestException:
        return "Invalid or Unavailable"

results = {}

for country, urls in news_sources.items():
    results[country] = {url: check_rss_feed(url) for url in urls}

for country, urls in results.items():
    print(f"{country}:")
    for url, status in urls.items():
        print(f"  {url} - {status}")
