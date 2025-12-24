# STT Dictation

A simple speech-to-text (STT) dictation tool that records audio, transcribes it using OpenAI's Whisper API, and copies the transcribed text to the clipboard.

## Features

- Records audio from the microphone
- Transcribes audio using OpenAI's Whisper API
- Copies transcribed text to the clipboard
- Provides audio feedback (beeps) for start, stop, and completion
- Includes a stop script to interrupt recording

## Requirements

- Python 3.x
- OpenAI API key (set in `.env` file)
- `sox` (for audio recording and playback)
- `wl-clipboard` (for clipboard functionality)

## Installation

1. Clone the repository:

```bash
git clone git@github.com:cfocoder/stt_dictation.git
cd stt-dictation
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install the required Python packages:

```bash
pip install openai python-dotenv
```

4. Install system dependencies:

- On Debian/Ubuntu:

```bash
sudo apt-get install sox wl-clipboard
```

- On macOS (using Homebrew):

```bash
brew install sox wl-clipboard
```

5. Create a `.env` file and add your OpenAI API key:

```bash
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

## Usage

1. Start the dictation tool:

```bash
./dictate.sh
```

2. Speak into the microphone. The tool will start recording and transcribe your speech.

3. Press `Ctrl+C` to stop recording.

4. The transcribed text will be copied to your clipboard.

5. If needed, you can stop the recording using the stop script:

```bash
./dictate-stop.sh
```

## Files

- `dictate.py`: Main Python script for recording and transcribing audio.
- `dictate.sh`: Bash script to activate the virtual environment and run the Python script.
- `dictate-stop.sh`: Bash script to stop the recording process.
- `.gitignore`: Specifies files and directories to ignore in Git.
- `README.md`: This file.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Contributing

Feel free to open issues or submit pull requests for improvements or bug fixes.

## Author

- [cfocoder](https://github.com/cfocoder)
