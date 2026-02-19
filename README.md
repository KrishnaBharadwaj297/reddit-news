# Reddit News Podcast Generator

A Python application that automatically:
1.  **Scrapes** top posts from your favorite subreddits (using RSS feeds).
2.  **Processes** the content into a news-style script.
3.  **Generates** an audio podcast using Text-to-Speech (gTTS).
4.  **Emails** the audio file to you daily.

## Prerequisites

-   Python 3.8+
-   A Gmail account (for sending emails)

## Installation

1.  Clone this repository or download the source code.
2.  Install the required dependencies:

```bash
./install.sh
```

Or manually:
```bash
./.venv/bin/pip install -r requirements.txt
```

## Configuration

### 1. Email Credentials (Gmail)
1.  Go to your Google Account settings.
2.  Search for **"App passwords"** (you must have 2-Step Verification enabled).
3.  Create a new app password for "Mail" and your device.
4.  Copy the 16-character password.

### 2. Application Config
Create a file named `config.yaml` in the root directory (if it doesn't exist) and populate it with your credentials:

```yaml
reddit:
  subreddits:
    - "technology"
    - "worldnews"
    - "science"
  limit: 5  # Number of posts per subreddit

email:
  smtp_server: "smtp.gmail.com"
  smtp_port: 587
  sender_email: "your_email@gmail.com"
  sender_password: "your_app_password" # Use the 16-char App Password, NOT your regular password
  recipient_email: "recipient_email@example.com"

app:
  schedule_time: "08:00" # 24-hour format
```

## Usage

Run the application:

```bash
# On Mac/Linux (or if you encounter "command not found: python")
python3 main.py

# OR if using the virtual environment you just installed into:
./.venv/bin/python main.py

# On Windows
python main.py
```

The application will run **immediately**, generate the podcast, email it to you, and then exit.


### Testing Immediately

To test the entire flow immediately without waiting for the schedule, you can uncomment the line `job()` in `main.py` (around line 50) and run the script.

## Troubleshooting

-   **Email Error**: Ensure you are using an **App Password** for Gmail, not your regular password. Check if your antivirus is blocking SMTP port 587.
-   **No Audio**: Ensure you have a working internet connection for gTTS to generate audio.
