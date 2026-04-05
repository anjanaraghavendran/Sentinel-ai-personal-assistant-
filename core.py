import time
from shared import state
from listener import initialize_recognizer, listen_for_command
from speaker import initialize_speaker, speak
from commands import handle_command

def run_assistant():
    print("Initializing microphone and speech recognition...")
    recognizer, microphone = initialize_recognizer()
    engine = initialize_speaker()
    
    wake_word = "hello ai"
    
    while True:
        state["status"] = "Listening..."
        print(f"[{state['status']}]")
        
        # We listen indefinitely for the wake word, so we can ignore timeouts here
        text = listen_for_command(recognizer, microphone)
        
        if text and wake_word in text:
            state["status"] = "Activated"
            print(f"[{state['status']}] Wake word detected.")
            speak(engine, "Hello Anjana")
            
            # Now listen for the next command
            while True:
                command_text = listen_for_command(recognizer, microphone)
                if command_text:
                    if "productive mode" in command_text or "lets go" in command_text or "let's go" in command_text:
                        state["status"] = "Executing Productive Mode"
                    
                    keep_running = handle_command(command_text, lambda t: speak(engine, t))
                    
                    # If stop was commanded, exit entirely
                    if not keep_running:
                        state["status"] = "Offline"
                        return
                        
                    # After executing the command, break out of 'Activated' loop to return to 'Listening...'
                    break
        
        time.sleep(0.1)
