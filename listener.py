import speech_recognition as sr

def initialize_recognizer():
    """Returns a SpeechRecognition Recognizer instance and Microphone instance."""
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    return recognizer, microphone

def listen_for_command(recognizer, microphone, timeout=3, phrase_time_limit=5):
    """
    Listens to the microphone and returns the transcribed text.
    Returns None if speech was unintelligible or a timeout occurred.
    """
    try:
        with microphone as source:
            # Adjust to ambient noise quickly
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            # Listen for a phrase
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            
        # Recognize speech using Google's free API
        text = recognizer.recognize_google(audio)
        return text.lower().strip()
    except sr.WaitTimeoutError:
        return None
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        print(f"Network error with speech recognition service: {e}")
        return None
