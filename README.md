# 🔗 WebRTC Video Chat with Flask & Socket.IO

A minimal peer-to-peer video chat web app built with **WebRTC**, **Flask**, and **Socket.IO**.  
Works on desktop and mobile (via ngrok for HTTPS tunneling).

> **This project is all about the vibe coding — simple, fun, and hands-on!**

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
    Open the HTTPS URL (e.g. `https://xxxxx.ngrok.io`) on your devices.

---

## 🧠 How It Works

- Browser captures video/audio using `getUserMedia()`
- WebRTC connects 2 peers directly with `RTCPeerConnection`
- STUN server (`stun.l.google.com`) negotiates external IP
- Flask-SocketIO is the **signaling server** (offer/answer/ICE exchange)
- Once connected, video streams directly between peers (P2P)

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

Created by **j.papontee** – feel free to use, modify, and share!

