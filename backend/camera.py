from picamzero import Camera
import io
import os
import tempfile

class VideoCamera(object):
    def __init__(self):
        self.camera = Camera()
        # picamzero is a high-level wrapper. 
        # We can configure it if needed, but defaults are usually fine for a start.

    def __del__(self):
        # Cleanup if necessary
        pass

    def get_frame(self):
        # picamzero's take_photo expects a file path, not a stream.
        # To avoid SD card wear and improve speed, we use /dev/shm (RAM disk) if available.
        temp_dir = '/dev/shm' if os.path.exists('/dev/shm') else tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, 'stream_frame.jpg')
        
        try:
            self.camera.take_photo(temp_path)
            with open(temp_path, 'rb') as f:
                return f.read()
        except Exception as e:
            print(f"Error capturing frame: {e}")
            return None
