import threading
from app import app
from core import run_assistant

def start_flask():
    print("Starting Web UI on http://127.0.0.1:5000")
    # run with use_reloader=False because we are running inside a thread/multithreaded setup
    app.run(host='127.0.0.1', port=5000, use_reloader=False, debug=False)

if __name__ == "__main__":
    print("Starting Sentinel AI...")
    
    # Start the assistant loop in a background thread
    assistant_thread = threading.Thread(target=run_assistant, daemon=True)
    assistant_thread.start()
    
    # Start the Flask app
    try:
        start_flask()
    except KeyboardInterrupt:
        print("Shutting down...")
