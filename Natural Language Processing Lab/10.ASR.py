
import speech_recognition as sr

recognizer = sr.Recognizer()

with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio)
    print("Recognized Text:", text)

except sr.UnknownValueError:
    print("Could not understand audio.")

except sr.RequestError as e:
    print("Recognition service error:", e)