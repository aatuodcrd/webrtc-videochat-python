# 🔗 WebRTC Video Chat with Flask & Socket.IO

A minimal peer-to-peer video chat web app built with **WebRTC**, **Flask**, and **Socket.IO**.  
Works on desktop and mobile (via ngrok for HTTPS tunneling).

---

## ✨ Features

- 📹 Peer-to-peer video calling (WebRTC)
- 🚦 Signaling via Flask-SocketIO (Eventlet)
- 📱 Mobile-friendly (HTTPS via ngrok)
- 🎛 Select camera device before starting
- 🎥 Toggle your own camera on/off
- 🧪 Great for learning WebRTC signaling and streaming

---

## 🚀 Getting Started

1. **Clone the repository**
    ```bash
    git clone https://github.com/aatuodcrd/webrtc-videochat-python.git
    cd webrtc-videochat-python
    ```

2. **Create and activate a virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **Run the server**
    ```bash
    python app.py
    ```
    App will be available at: `http://localhost:5050`

5. **(Optional) Use ngrok for HTTPS**
    ```bash
    ngrok http 5050
    ```
    Then restart the server allowing that origin, and open the HTTPS URL on your devices:
    ```bash
    ALLOWED_ORIGINS=https://xxxxx.ngrok-free.app python app.py
    ```
    By default the signaling server only accepts connections from its own origin.

---

## 🧠 How It Works

- Browser captures video/audio using `getUserMedia()`
- WebRTC connects 2 peers directly with `RTCPeerConnection`
- STUN server (`stun.l.google.com`) negotiates external IP
- Flask-SocketIO is the **signaling server** (offer/answer/ICE exchange)
- Once connected, video streams directly between peers (P2P)

---

## ⚠️ Limitations

- **STUN only, no TURN server.** Peers behind symmetric NAT or strict corporate/mobile networks may fail to connect. Add a TURN server (e.g. coturn) to `iceServers` in `templates/index.html` for reliable connectivity.
- **One room, two peers.** Signaling broadcasts to every connected client; there are no rooms or authentication, so don't expose it publicly for long.

---

## 🖼 UI Overview

- 📱 Fullscreen remote video
- 🖼 Local video as a small corner preview
- 🎛 Dropdown to choose available cameras
- 🔘 Button to toggle local camera on/off

---

## 📁 Project Structure

```
webrtc-videochat-python/
├── app.py                  # Flask server with signaling
├── requirements.txt        # Python dependencies
├── templates/
│   └── index.html          # WebRTC logic and UI
├── LICENSE
└── README.md
```

---

## 🛠 Tech Stack

- Python 3.10+
- Flask
- Flask-SocketIO
- Eventlet
- WebRTC APIs (JS)
- ngrok (for HTTPS tunneling)

---

## 🧑‍💻 Author

Created by **j.papontee** – feel free to use, modify, and share under the [MIT License](LICENSE).

