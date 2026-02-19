import logging
import random

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def clean_text(text):
    if not text:
        return ""
    # Simple cleanup
    return text.replace('\n', ' ').strip()

def process_content(scraped_data):
    logging.info("Processing content into dialogue...")
    
    # Dialogue format: List of tuples (Speaker, Text)
    # Speakers: "Alex" (Main Host), "Sarah" (Co-Host)
    dialogue = []
    
    # Intro
    dialogue.append(("Alex", "Welcome back to your daily Reddit News Podcast. I'm Alex."))
    dialogue.append(("Sarah", "And I'm Sarah. We've got some interesting stories for you today from across the internet."))
    dialogue.append(("Alex", "Let's dive right in."))

    if not scraped_data:
        dialogue.append(("Sarah", "Actually, it looks like it's a slow news day. We couldn't find any stories."))
        return dialogue

    current_subreddit = ""
    
    for item in scraped_data:
        title = clean_text(item['title'])
        text = clean_text(item['text'])
        subreddit = item['subreddit']
        
        # Subreddit transition
        if subreddit != current_subreddit:
            current_subreddit = subreddit
            transitions = [
                f"Coming up from r slash {subreddit}.",
                f"Moving on to r slash {subreddit}.",
                f"Here's what's trending in r slash {subreddit}."
            ]
            dialogue.append(("Alex", random.choice(transitions)))
        
        # Story presentation - alternating logic could be better, but simple for now
        dialogue.append(("Sarah", f"{title}."))
        
        # Add summary if available
        if text and len(text.split()) > 10:
            summary_intro = [
                "Here's the gist of it.",
                "The post says:",
                "According to the OP:"
            ]
            # Split long text for better flow
            snippet = text[:250] + ("..." if len(text) > 250 else "")
            dialogue.append(("Sarah", f"{random.choice(summary_intro)} {snippet}"))
            
            # Host reaction to make it interactive
            reactions = [
                "That is fascinating.",
                "Interesting perspective.",
                "I see.",
                "Wow, crazy.",
                "Good to know.",
                "I hadn't thought of that.",
                "Big if true."
            ]
            dialogue.append(("Alex", random.choice(reactions)))

        # Natural transitions between stories within the same subreddit
        story_transitions = [
            "In other news...",
            "Moving on...",
            "What else is happening?",
            "Checking the next headline...",
            "Also trending today...",
            "On a different note..."
        ]
        dialogue.append(("Alex", random.choice(story_transitions)))

    # Outro
    dialogue.append(("Sarah", "That wraps up our stories for today."))
    dialogue.append(("Alex", "Thanks for listening. We'll catch you tomorrow."))
    dialogue.append(("Sarah", "Bye!"))

    return dialogue

if __name__ == "__main__":
    # Dummy data test cases
    dummy_data = [
        {
            'title': "Python 4.0 released",
            'subreddit': "python",
            'url': "http://example.com",
            'score': 1000,
            'text': "It has finally arrived with new features...",
            'comments': []
        }
    ]
    script = process_content(dummy_data)
    for speaker, line in script:
        print(f"{speaker}: {line}")
