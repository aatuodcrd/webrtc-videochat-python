import os

from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
# Same-origin only by default. Behind ngrok, set ALLOWED_ORIGINS to your https tunnel URL
# (comma-separated for several).
origins = os.environ.get("ALLOWED_ORIGINS")
socketio = SocketIO(app, cors_allowed_origins=origins.split(",") if origins else None)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('signal')
def signal_handler(data):
    emit('signal', data, broadcast=True, include_self=False)
    
if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5050)


# original web socket + webRTC