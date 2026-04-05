import pyttsx3

def initialize_speaker():
    """Initializes and returns the pyttsx3 engine."""
    engine = pyttsx3.init()
    # Configure voice properties for a pleasant AI voice
    engine.setProperty('rate', 170)
    # Prefer female voice if available
    voices = engine.getProperty('voices')
    for voice in voices:
        if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    return engine

def speak(engine, text):
    """Speaks the provided text using the given engine."""
    print(f"Assistant says: '{text}'")
    engine.say(text)
    engine.runAndWait()
