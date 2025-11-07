
import cv2

def sample_keyframes(path, start_sec, end_sec, every_sec=1.0):
    cap = cv2.VideoCapture(path)
    frames = []
    cap.set(cv2.CAP_PROP_POS_MSEC, start_sec * 1000)
    t = start_sec
    while t <= end_sec:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, frame = cap.read()
        if not ok:
            break
        frames.append((t, frame))
        t += every_sec
    cap.release()
    return frames
