import speech_recognition as sr
import pyttsx3
import json

# Load FAQs from JSON file
with open("faqs.json", "r") as f:
    faqs = json.load(f)

# Initialize speech engines
listener = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def find_answer(question):
    for faq in faqs:
        if question.lower() in faq["question"].lower():
            return faq["answer"]
    return "Sorry, I don't know the answer to that."

# Main program
print("🎤 Voice Chatbot is ready! Speak into the mic...")
speak("Hello! I am your voice chatbot. You can ask me questions now.")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            text = listener.recognize_google(voice)
            print(f"🧑 You said: {text}")

            # Get answer
            answer = find_answer(text)
            print(f"🤖 Bot: {answer}")
            speak(answer)

    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please try again.")
    except KeyboardInterrupt:
        print("👋 Exiting...")
        speak("Goodbye!")
        break
