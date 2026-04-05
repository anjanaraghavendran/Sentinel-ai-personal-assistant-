from flask import Flask, render_template, jsonify
from shared import state

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/status')
def get_status():
    return jsonify({"status": state["status"]})
