
import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Voice settings
engine.setProperty('rate', 150)    # Speaking speed
engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

# Display available voices
voices = engine.getProperty('voices')

print("Available Voices:")
for index, voice in enumerate(voices):
    print(index, voice.name)

# Select voice
engine.setProperty('voice', voices[0].id)

# Get text from user
text = input("Enter text to convert into voice: ")

# Convert text to speech
engine.say(text)

# Play voice
engine.runAndWait()

print("Voice conversion completed!")
