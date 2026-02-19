import logging
import yaml
import asyncio
from scraper import scrape_reddit
from processor import process_content
from audio import generate_audio_file
from emailer import send_email

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def load_config():
    with open("config.yaml", "r") as file:
        return yaml.safe_load(file)

async def job():
    logging.info("Starting podcast generation job...")
    try:
        # Step 1: Scrape
        data = scrape_reddit()
        if not data:
            logging.warning("No data scraped. Skipping job.")
            return

        # Step 2: Process (Dialogue)
        dialogue = process_content(data)
        
        # Step 3: Generate Audio (Async)
        audio_file = await generate_audio_file(dialogue)
        
        # Step 4: Email
        send_email(audio_file)
        
        logging.info("Job completed successfully.")

    except Exception as e:
        logging.error(f"Job failed: {e}")

def main():
    logging.info(f"Application started.")
    asyncio.run(job())

if __name__ == "__main__":
    main()
