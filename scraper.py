import feedparser
import yaml
import logging
import requests
import re

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_config():
    with open("config.yaml", "r") as file:
        return yaml.safe_load(file)

def clean_html(raw_html):
    if not raw_html:
        return ""
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, '', raw_html)
    return cleantext

def scrape_reddit():
    config = load_config()
    scraped_data = []
    
    # Reddit blocks requests without a typical User-Agent
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    for subreddit_name in config['reddit']['subreddits']:
        logging.info(f"Scraping subreddit: {subreddit_name} via RSS")
        limit = config['reddit'].get('limit', 5)
        url = f"https://www.reddit.com/r/{subreddit_name}/hot.rss?limit={limit}"
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            feed = feedparser.parse(response.content)
            
            # Check if feed extraction worked
            if not feed.entries:
                logging.warning(f"No entries found for r/{subreddit_name}. Response code: {response.status_code}")
                continue

            for entry in feed.entries[:limit]:
                # RSS feeds for Reddit can be a bit messy with HTML in the content
                # We'll try to extract the main content from 'content' or 'summary'
                
                content_html = ""
                if 'content' in entry:
                    content_html = entry.content[0].value
                elif 'summary' in entry:
                    content_html = entry.summary
                
                clean_text = clean_html(content_html)
                
                post_data = {
                    'title': entry.title,
                    'subreddit': subreddit_name,
                    'url': entry.link,
                    'score': 0, # RSS doesn't reliably provide score
                    'text': clean_text[:500], # Limit body text
                    'comments': [] # RSS doesn't include comments
                }
                scraped_data.append(post_data)
                
        except Exception as e:
            logging.error(f"Error scraping r/{subreddit_name}: {e}")
            continue
    
    return scraped_data

if __name__ == "__main__":
    # Test scraping
    try:
        data = scrape_reddit()
        if not data:
            print("No data scraped.")
        for item in data:
            print(f"Title: {item['title']}")
            print(f"Subreddit: {item['subreddit']}")
            print(f"Text Snippet: {item['text'][:50]}")
            print("-" * 20)
    except Exception as e:
        print(f"Error: {e}")
