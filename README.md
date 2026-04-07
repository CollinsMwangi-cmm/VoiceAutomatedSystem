# Ceebot Personal Assistant

Ceebot is a Python-based personal assistant named "Jarvis" designed to help you with everyday tasks through simple text or voice-based commands. Ceebot leverages local AI modeling using Ollama, fetches live weather data, organizes your to-do lists, handles Spotify playback, and even runs as a traditional chatbot when needed.

## ✨ Features

* **Local AI Processing**: Uses Ollama with a custom `jarvis` model for private, intelligent conversational capabilities.
* **Weather Integration**: Can check the current weather in any city using the OpenWeatherMap API directly through Ollama tool-calling.
* **Task Management**: Easily add, view, mark complete, or remove tasks via natural language commands (persisted in `tasks.json`).
* **Spotify Control**: Play songs or inquire about your liked/recent songs via Spotify API integration.
* **Open System Apps**: Quickly launch applications like Calculator or Spotify.
* **Voice & Wake Word Ready**: Configured for wake word detection (`openwakeword`) and voice recognition (Google Speech Recognition) with TTS responses (`pyttsx3`). *(Currently optimized for text mode).*
* **Built-in Quiz App**: Includes a small terminal-based mini-quiz to play in `Greetings.py`.

## 📂 Project Structure

* `app.py`: The main entry point for the assistant containing conversational flow, wake-word detection, and command routing.
* `todoapp.py`: Contains CRUD functionalities for local task management via a JSON file.
* `weatherAPI.py`: Provides the function to fetch real-time weather from OpenWeatherMap.
* `spotify.py`: Handles authenticating and fetching data via Spotipy.
* `Greetings.py`: A standalone mini quiz game.
* `requirements.txt`: The required dependencies for your environment.
* `.env`: Environment variables file mapping internal API keys (must be created).

## 🚀 Getting Started

### 1. Prerequisites

Ensure you have the following installed on your system:
* **Python 3.8+**
* An activated **Ollama** server running locally (`ollama serve`). You also need to have pulled/created a model named `jarvis` (e.g., `ollama pull llama3` and create a Modelfile for Jarvis).

### 2. Installation

1. **Clone or Navigate to the project directory:**
   ```bash
   cd Ceebot-personalassistant
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

3. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```

### 3. Environment Variables

Create a `.env` file in the root directory and add the necessary API credentials:

```ini
# OpenWeatherMap API Key
WEATHER_API_KEY="your_openweathermap_api_key_here"

# Spotify Credentials (Required for Spotify features)
SPOTIPY_CLIENT_ID="your_spotify_client_id"
SPOTIPY_CLIENT_SECRET="your_spotify_client_secret"
SPOTIPY_REDIRECT_URI="http://localhost:8888/callback"
```

### 4. Usage

To start chatting with Ceebot, run the main `app.py` wrapper:

```bash
python app.py
```

Currently, the interface launches in "TEXT MODE". Type commands like:
* `"open calculator"`
* `"what is the weather in Nairobi?"`
* `"add task read an article"`
* `"complete task read an article"`
* `"show list"`
* `"liked songs"`

To exit the app, type `exit` or `stop`.

## 🛠️ Future Improvements / Guide 

* **Microphone Enablement**: Uncomment the audio chunk reading inside the `convo_flow()` loop in `app.py` to re-enable continuous audio listening and wakeword detection.
* **Spotify Playback Fixes**: The `app.py` script references `search_for_song()` and `search_for_artist()` which need to be fully mapped or implemented in `spotify.py`. 
* **Audio PyAudio Issues**: Make sure that dependencies matching your system architecture (like PyAudio) are installed correctly (you may need `pip install pipwin` then `pipwin install pyaudio` on Windows).

--- 

*Enjoy interacting with your assistant! Feel free to modify and expand its capabilities.*
