from flask import Flask, Response
from flask_cors import CORS
from camera import VideoCamera
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')
        else:
            # If camera fails, wait a bit before retrying to avoid CPU spin
            time.sleep(0.1)

@app.route('/video_feed')
def video_feed():
    return Response(gen(VideoCamera()),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def index():
    return "Raspberry Pi Camera Stream Backend is Running!"

if __name__ == '__main__':
    # host='0.0.0.0' allows access from other devices on the network
    app.run(host='0.0.0.0', port=5000, debug=True)
