from gtts import gTTS

text = input("Enter text: ")

tts = gTTS(text=text, lang='en')
tts.save("output.mp3")

print("Audio file generated successfully!")
