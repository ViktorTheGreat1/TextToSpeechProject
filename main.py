import speech_recognition as sr
import pyttsx3 as tts
from googletrans import Translator
import random

#initialize text-to-speech engine
def speak(text, language='en', speed=150):
    engine = tts.init()
    engine.setProperty('rate', speed) #Speed of speech
    voices = engine.getProperty('voices')

    #Set voice for English or other language if supported by pyttsx3
    if language == 'en':
        engine.setProperty('voice', voices[0].id) # English voice
    else:
        engine.setProperty('voice', voices[1].id) # Other language voice (if available)
    
    engine.say(text)
    engine.runAndWait()


def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Please speak now in English...")
        audio = recognizer.listen(source)

    try:
        print("???? Recognizing speech...")
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"???? You said: {text}")
        return text 
    except sr.UnknownValueError:
        print("???? Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"???? API Error: {e}")
    return ""

#Translate text using Google Translate API
def translate_text(text, target_language="es"):
    translator = Translator()
    translated = translator.translate(text, dest=target_language)
    print(f"???? Translated text: {translated.text}")
    return translated.text

def desplay_language_options():
    print("Available languages for translation:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")
    
    #User selects language
    choice = input("Please select the target language number (1-8): ")
    language_dict = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }

    return language_dict.get(choice, "es") #Default to Spanish if invalid choice
def show_options():
    print("These are the available options:")
    print("1. Translate English speech to another language")
    print("2. Show sample phrases")
    print("3. Jokes")
    print("4. Exit")

def change_speed():
    speed = int(input("Enter desired speed (default is 150, lower is slower, higher is faster): "))
    return speed
#main function
def main():
    while True:
        option = input("Please select an option (1-4): ")
        if option == "4":
            print("Exiting the program. Goodbye!")
            break
        elif option == "1":
            # Step 1: Display language options and get user's choice
            target_language = desplay_language_options()

            # Step 2: Convert speech to text
            original_text = speech_to_text()

            if original_text:
                # Step 3: Translate text
                translated_text = translate_text(original_text, target_language=target_language)

                print("Do you want to change the speech speed? (y/n)")
                change_speed_option = input().lower()
                if change_speed_option == 'y':
                    speed = change_speed()
                else:
                    speed = 150
                # Step 4: Speak out the translated text
                speak(translated_text, language="en", speed=speed)
                print("Translation spoken out!")
        elif option == "2":
            sample_phrases = [
                "Hello, how are you?",
                "What is your name?",
                "Where is the nearest restaurant?",
                "Can you help me?",
                "Thank you very much!"
            ]
            random_phrase = random.choice(sample_phrases)
            print("Do you want to change the speech speed? (y/n)")
            change_speed_option = input().lower()
            if change_speed_option == 'y':
                speed = change_speed()
            else:
                speed = 150
            speak(random_phrase, speed=speed)
            print(f"Sample Phrase: {random_phrase}")
        elif option == "3":
            jokes = [
                "Why did the scarecrow win an award? Because he was outstanding in his field!",
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the bicycle fall over? Because it was two-tired!",
                "What do you call fake spaghetti? An impasta!",
                "Why did the math book look sad? Because it had too many problems!"
            ]
            random_joke = random.choice(jokes)
            print("Do you want to change the speech speed? (y/n)")
            change_speed_option = input().lower()
            if change_speed_option == 'y':
                speed = change_speed()
            else:
                speed = 150
            speak(random_joke, speed=speed)
            print(f"Joke: {random_joke}")
        else:
            print("Invalid option. Please try again.")
            

if __name__ == "__main__":
    show_options()
    main()