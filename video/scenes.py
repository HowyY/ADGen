# video/scenes.py  —— 替换原文件
import cv2
import numpy as np

def _hist_diff(prev_bgr, curr_bgr, bins=(32,32,32)):
    prev = cv2.cvtColor(prev_bgr, cv2.COLOR_BGR2HSV)
    curr = cv2.cvtColor(curr_bgr, cv2.COLOR_BGR2HSV)
    hist_prev = cv2.calcHist([prev], [0,1,2], None, bins, [0,180, 0,256, 0,256])
    hist_curr = cv2.calcHist([curr], [0,1,2], None, bins, [0,180, 0,256, 0,256])
    cv2.normalize(hist_prev, hist_prev)
    cv2.normalize(hist_curr, hist_curr)
    return float(cv2.compareHist(hist_prev, hist_curr, cv2.HISTCMP_BHATTACHARYYA))

def detect_scenes(path, threshold=0.35, min_scene_len=12):
    """
    纯 OpenCV 场景切分，不依赖 PySceneDetect。
    - threshold: 0~1，越小越敏感（建议 0.30~0.45）
    - min_scene_len: 最小镜头长度（帧数）
    """
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        raise RuntimeError(f"Failed to open video: {path}")

    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    min_len_frames = max(1, int(min_scene_len))

    scenes = []
    ok, prev = cap.read()
    if not ok:
        cap.release()
        return []

    last_cut = 0
    for f in range(1, total_frames):
        ok, frame = cap.read()
        if not ok:
            break
        d = _hist_diff(prev, frame)
        if d >= threshold and (f - last_cut) >= min_len_frames:
            s = last_cut / fps
            e = f / fps
            if e - s >= 0.3:
                scenes.append((s, e))
                last_cut = f
        prev = frame

    end_time = (total_frames / fps) if total_frames > 0 else (cap.get(cv2.CAP_PROP_POS_MSEC)/1000.0)
    if end_time > (last_cut / fps):
        scenes.append((last_cut / fps, end_time))

    cap.release()
    return scenes
