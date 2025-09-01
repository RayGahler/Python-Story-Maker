# Python Story Maker

Python Story Maker is an automated pipeline for generating, narrating, and uploading dramatic first-person stories as videos to social media platforms like Instagram, TikTok, and YouTube.

---

## Features

- **AI Story Generation:** Uses AWS Bedrock to generate dramatic, first-person stories based on your prompts.
- **Text-to-Speech:** Converts generated stories to speech using Amazon Polly.
- **Video Creation:** Overlays narration and text onto video backgrounds, with automatic thumbnail generation.
- **Video Upload:** Supports uploading videos to Instagram, TikTok, and YouTube.
- **Recovery:** Resume unfinished video creation from the last saved state.

---

## Requirements

- Python 3.8+
- AWS credentials with access to Bedrock and Polly
- Social media credentials (Instagram, TikTok) if you want to upload automatically
- [dotenv](https://pypi.org/project/python-dotenv/) for environment variable management
- Other dependencies listed in `requirements.txt`

---

## Setting Up a Virtual Environment

It is recommended to use a Python virtual environment to manage dependencies.

### On Linux/macOS

```sh
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### On Windows

```sh
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

To deactivate the virtual environment, simply run:
```sh
deactivate
```

---

## Setup

1. **Run the Setup Script:**

   ```sh
   python setup.py
   ```

   - This will guide you through configuring your `.env` file and creating necessary folders.
   - You will be prompted for AWS and social media credentials, as well as optional AI settings.

2. **Prepare Input Files:**
   - Place background videos in `in/Videos/`
   - Place thumbnail images in `in/Thumbnails/`
   - Place music files in `in/Music/` (optional)

3. **(Optional) Download YouTube videos for backgrounds:**

   ```sh
   python YoutubeDownloaderUtil.py
   ```

---

## Usage

Start the main program:

```sh
python main.py
```

- Enter your story prompt at the `You:` prompt.
- The program will generate a story, create narration, overlay text, and produce a video.
- Videos are saved in `out/Videos/`.
- If enabled, videos are uploaded to Instagram and TikTok automatically.

### Recovery

If the process is interrupted, type `recover` at the prompt to resume from the last saved state.

---

## Directory Structure

- `main.py` - Main entry point for the pipeline.
- `setup.py` - Setup and configuration script.
- `StoryCreator.py` - Handles story generation.
- `SpeechCenter.py` - Handles text-to-speech.
- `VideoCenter.py` - Handles video creation and text overlay.
- `UploadCenter.py` - Handles uploading to social platforms.
- `YoutubeDownloaderUtil.py` - Download YouTube videos for use as backgrounds.
- `out/` - Output directory for generated videos and temp files.
- `in/` - Input directory for template videos, thumbnails, and music.

---

## Notes

- You must configure your AWS and social media credentials before running.
- Charges may apply for AWS Bedrock and Polly usage.

---

## License

MIT License

---

*This project automates the creation and sharing of dramatic stories as videos. For educational and entertainment use only.*
