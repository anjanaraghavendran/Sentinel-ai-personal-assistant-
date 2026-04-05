import webbrowser

def handle_command(command, speak_func):
    """
    Evaluates the command string and executes the corresponding action.
    Returns True if the assistant should stay active and go back to listening for the wake word.
    Returns False ONLY if the assistant loop should completely terminate.
    """
    if "lets go" in command or "let's go" in command:
        speak_func("Entering productive mode")
        urls = [
            "https://chat.openai.com",
            "https://mail.google.com",
            "https://leetcode.com",
            "https://web.whatsapp.com/"
        ]
        for url in urls:
            webbrowser.open_new_tab(url)
    elif "stop" in command:
        speak_func("Shutting down Sentinel AI. Goodbye Anjana.")
        return False
    else:
        speak_func("I didn’t understand that command")
        
    return True
