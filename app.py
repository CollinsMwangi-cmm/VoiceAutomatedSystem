import requests
import openwakeword
import pyttsx3
import speech_recognition as sr
import subprocess
from todoapp import add_task, delete_task, view_tasks, load_task, mark_task
from spotify import *
import pyaudio
import os
import ollama
from weatherAPI import get_current_weather

def get_my_location():
    try:
        response = requests.get("https://ipapi.co/json/", timeout=5).json()
        city = response["city"]
        country = response["country_name"]
        return f"{city}, {country}"
    except Exception as e:
        print("Error", str(e))
        return "Could not get location please try again"
# Fetch the exact location right as the app starts
current_location = get_my_location()

chat_history = [
    {
        'role': 'system',
        'content': f'You are Jarvis, a highly capable voice assistant. Your user is Collins, and you are both currently located in {current_location}. If the user asks for the weather or location-based data but does not specify a city, ALWAYS default to {current_location}. You have access to real-time tools. When a tool provides data, summarize it in one short, natural sentence. NEVER use asterisks or markdown.'
    }
]


openwakeword.utils.download_models()
owwModel = openwakeword.Model(
    wakeword_models=["hey_jarvis"],
    inference_framework="onnx"
)

def ask_jarvis_local(user_input):
    global chat_history
    try:
        # Adds your message to his permanent memory
        chat_history.append({ 'role': 'user', 'content':user_input })

        # Memory Management: Keep the list from getting too massive
        if len(chat_history) > 12:
            chat_history = [chat_history[0]] + chat_history[-10:]

        response = ollama.chat(
            model="jarvis",
            messages=chat_history,
            tools = [
                {
                    "type": "function",
                    "function" : {
                        "name": "get_current_weather",
                        "description" : "Get the current weather for a given city",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "city": {
                                    "type": "string",
                                    "description": "The city or location by its name",
                                },
                            },
                            "required": ["city"],
                        },
                    },
                },

            ]
            )
        response_message = response["message"]

        if response_message.get('tool_calls'):
            chat_history.append(response_message)
            for tool_call in response_message["tool_calls"]:
                function_name = tool_call['function']['name']
                function_args = tool_call['function']['arguments']


                if function_name == "get_current_weather":
                    city_to_check = function_args['city']
                    print(f"Jarvis is checking the weather for: {city_to_check}...")
                    weather_data = get_current_weather(city_to_check)

                    chat_history.append(
                        {
                        "role": "tool",
                        "content": str(weather_data)
                        },
                    )


            temp_history = chat_history.copy()
            temp_history.append({
                "role": "system",
                "content": "You just received data from a tool. Summarize it naturally to answer the user's latest prompt. Do not use asterisks."
            })

            second_response = ollama.chat(
            model="jarvis",
            messages=temp_history,
            )

            final_text = second_response['message']['content']
            chat_history.append({"role": 'assistant', 'content': final_text})
            return final_text

        final_text = response_message.get('content', '')
        # If for some reason the model didn't provide content (common with tool-enabled models)
        if not final_text:
            # Quick second call without tools to get a simple response
            fallback_res = ollama.chat(model="jarvis", messages=chat_history)
            final_text = fallback_res['message']['content']
        chat_history.append({'role':'assistant', 'content': final_text})
        return final_text


    except Exception as e:
        return f"Error: {str(e)}"



FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
CHUNK = 1280

audio = pyaudio.PyAudio()
mic_stream = audio.open(format=FORMAT, channels=CHANNELS,
                        rate=RATE, input=True,
                        frames_per_buffer=CHUNK)

load_dotenv()

    

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening")
        audio = r.listen(source)
        
        try:
            command = r.recognize_google(audio, language = "en-us")
            print("Jarvis thinks you said: ", command)
            return command.lower()
        except Exception as e:
            print("Exception: ", str(e))
            return "None"
        

def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice',voices[0].id)
    print("Gemini: ", text , "\n")
    engine.say(text)
    engine.runAndWait()




def convo_flow():
    load_task()

    #print("\nListening for wake word 'Bruno'...")
    print("\n" + "=" * 40)
    print("   TEXT MODE ACTIVATED - ")
    print("=" * 40)
    print("Type your commands below. Type 'exit' to quit.\n")

    while True:

        """
        # 1. Read a tiny chunk of audio from the microphone
        pcm = mic_stream.read(CHUNK, exception_on_overflow=False)
        audio_data = np.frombuffer(pcm, dtype=np.int16)

        # 2. Feed the audio into the openwakeword model
        prediction = owwModel.predict(audio_data)

        # 3. Check if the wake word was detected
        # Get the name of your loaded model (it's usually the filename without .onnx)
        model_name = list(owwModel.prediction_buffer.keys())[0]
        score = owwModel.prediction_buffer[model_name][-1]

        # If the score is high enough, the wake word was spoken!
        if score > 0.5:  # You can adjust this threshold between 0.1 and 1.0
            print(f"\nWake word detected! (Score: {score:.2f})")

            # Briefly stop the continuous stream so SpeechRecognition can use the mic
            mic_stream.stop_stream()

            # Bruno acknowledges he heard you
            speak("Yes?")

            # Listen for the actual command
            user_input = take_command()

"""


        user_input = input("you: ").lower().strip()

        if user_input.lower() == 'exit':
            pass


        elif "open calculator" in user_input.lower():
            subprocess.Popen('calc.exe')


        elif "open spotify" in user_input.lower():
            subprocess.Popen('spotify.exe')


        elif "play" in user_input.lower():
            song_or_artist = user_input.lower().split("play")[-1].strip()
            uri = search_for_song(token, song_or_artist)
            if not uri:
                uri = search_for_artist(token, song_or_artist)


            if uri:
                os.system(f'start {uri}')
                speak(f"playing {song_or_artist} on Spotify")
            else:
                speak("Song not found")

        elif "liked songs" in user_input.lower() or "recent songs" in user_input.lower():
            result = liked_playlist()
            speak(result)

        elif "add task" in user_input.lower():
            task = user_input.split("add task")[-1].strip()
            result = add_task(task)
            speak(result)


        elif "remove task"  in user_input.lower():
            ref = user_input.split("remove task")[-1].strip()
            if ref.isdigit():
                result = delete_task(int(ref)-1)
            else:
                result = delete_task(ref)
            speak(result)


        elif "show list" in user_input.lower():
            result = view_tasks()
            speak(result)

        elif "complete task" in user_input.lower():
            task_ref = user_input.split("complete task")[-1].strip()
            if task_ref.isdigit():
                result = mark_task(int(task_ref)-1)
            else:
                result = mark_task(task_ref)
            speak(result)




        elif "stop" in user_input.lower():
            speak("Goodbye!")
            break

        elif user_input == "none" or user_input == "none":
            pass

        else:
            response_text = ask_jarvis_local(user_input)
            speak(response_text)




    
def main():
    convo_flow()

main()