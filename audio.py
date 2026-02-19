import asyncio
import edge_tts
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Voice mapping
VOICES = {
    "Alex": "en-US-GuyNeural",
    "Sarah": "en-US-AriaNeural"
}

async def generate_audio_file(dialogue, output_file="podcast.mp3"):
    logging.info("Generating audio file with edge-tts...")
    
    # Remove existing file if it exists
    if os.path.exists(output_file):
        os.remove(output_file)

    try:
        # Open the output file in append binary mode
        with open(output_file, "wb") as final_mp3:
            for speaker, text in dialogue:
                voice = VOICES.get(speaker, "en-US-GuyNeural")
                logging.info(f"Generating audio for {speaker} ({voice})...")
                
                communicate = edge_tts.Communicate(text, voice)
                
                # Stream the audio to the file directly
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        final_mp3.write(chunk["data"])
                        
        logging.info(f"Audio saved to {output_file}")
        return output_file

    except Exception as e:
        logging.error(f"Failed to generate audio: {e}")
        raise e

if __name__ == "__main__":
    # Test audio generation
    test_dialogue = [
        ("Alex", "This is a test of the new audio system."),
        ("Sarah", "And this is Sarah speaking.")
    ]
    asyncio.run(generate_audio_file(test_dialogue, "test_audio.mp3"))
