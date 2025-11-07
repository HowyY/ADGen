
import cv2

def estimate_motion(prev_bgr, curr_bgr):
    prev = cv2.cvtColor(prev_bgr, cv2.COLOR_BGR2GRAY)
    curr = cv2.cvtColor(curr_bgr, cv2.COLOR_BGR2GRAY)
    flow = cv2.calcOpticalFlowFarneback(prev, curr, None, 0.5, 3, 15, 3, 5, 1.2, 0)
    dx = float(flow[...,0].mean())
    dy = float(flow[...,1].mean())
    return {"dx": dx, "dy": dy}
