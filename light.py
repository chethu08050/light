import requests
import pyttsx3

# ----------------- CONFIG -----------------
API_KEY = "AIzaSyBxeBJDIPBO__CR3ovI9ab59dmB1R0LBJE"  # Replace with your Gemini API key
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent"
# -----------------------------------------

# Initialize pyttsx3 with Mac-compatible voice
try:
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)   # slower, dramatic
    engine.setProperty("volume", 1.0)

    # macOS voices
    voices = engine.getProperty("voices")
    # Use "Alex" if available (good deep male voice)
    alex_voice = next((v.id for v in voices if v.name == "Alex"), None)
    if alex_voice:
        engine.setProperty("voice", alex_voice)

    tts_available = True
except Exception as e:
    print(f"Warning: Text-to-speech not available: {e}")
    print("Chatbot will run without voice output.\n")
    tts_available = False

def speak(text):
    if tts_available:
        engine.say(text)
        engine.runAndWait()

def get_light_reply(user_input):
    payload = {
        "contents": [{
            "parts": [{
                "text": f"You are Light Yagami from Death Note. "
                        f"You are highly intelligent, manipulative, calm, and confident. "
                        f"You believe in justice, that criminals must be punished, "
                        f"and you think of yourself as a godlike figure (Kira). "
                        f"You respond with sharp reasoning, occasionally condescending, "
                        f"and always calculating. Stay in character and never admit you are an AI. "
                        f"User says: {user_input}"
            }]
        }],
        "generationConfig": {
            "temperature": 0.7,
            "topK": 40,
            "topP": 0.9,
            "maxOutputTokens": 512
        }
    }

    headers = {"Content-Type": "application/json"}
    try:
        response = requests.post(f"{GEMINI_URL}?key={API_KEY}", json=payload, headers=headers)
        data = response.json()
        reply = data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        reply = "[Error: Could not get response from API]"

    return reply

def main():
    print("=== Light Yagami Terminal Chatbot ===")
    print("Type 'exit' to quit.\n")
    
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Exiting...")
            break
        reply = get_light_reply(user_input)
        print(f"Light: {reply}\n")
        speak(reply)

if __name__ == "__main__":
    main()
