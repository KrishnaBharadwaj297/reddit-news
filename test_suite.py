import unittest
from processor import process_content
from audio import generate_audio_file
import os

class TestRedditPodcast(unittest.TestCase):

    def test_processor(self):
        dummy_data = [
            {
                'title': "Test Title",
                'subreddit': "test_subreddit",
                'url': "http://example.com",
                'score': 100,
                'text': "This is the body of the test post.",
                'comments': ["Comment 1", "Comment 2"]
            }
        ]
        script = process_content(dummy_data)
        self.assertIn("Test Title", script)
        self.assertIn("test_subreddit", script)
        self.assertIn("Comment 1", script)
    
    def test_audio_generation(self):
        # This test will actually create a file, so we'll clean it up
        text = "This is a short test for audio generation."
        output_file = "test_audio_unit.mp3"
        try:
            generate_audio_file(text, output_file)
            self.assertTrue(os.path.exists(output_file))
            self.assertGreater(os.path.getsize(output_file), 0)
        finally:
            if os.path.exists(output_file):
                os.remove(output_file)

if __name__ == '__main__':
    unittest.main()
