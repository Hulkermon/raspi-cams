# Raspberry Pi Camera Stream

This project streams video from a Raspberry Pi to a Vue.js web application using MJPEG.

## Prerequisites

- Python 3 installed on the Raspberry Pi.
- Node.js installed on your development machine (or the Pi if you build there).
- A Raspberry Pi with a camera module connected and enabled.

## Setup & Running

### 1. Backend (Run on Raspberry Pi)

Navigate to the `backend` directory:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
python app.py
```

The server will start on port `5000`.

### 2. Frontend (Run on your Laptop/PC or the Pi)

Navigate to the `frontend` directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

**Configuration:**
Open `src/components/CameraFeed.vue` and update the `backendUrl` to point to your Raspberry Pi's IP address.
Example:
```javascript
const backendUrl = ref('http://192.168.1.100:5000/video_feed')
```

Run the development server:

```bash
npm run dev
```

Open your browser and navigate to the URL shown (usually `http://localhost:3000`).
