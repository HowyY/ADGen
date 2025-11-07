
import pysrt

def load_subs(srt_path):
    subs = pysrt.open(srt_path, encoding='utf-8')
    timeline = []
    for s in subs:
        timeline.append((s.start.ordinal/1000.0, s.end.ordinal/1000.0, s.text.strip()))
    return timeline

def find_gaps(timeline, scene_start, scene_end, min_gap=1.0):
    # identify dialogue windows intersecting scene
    windows = [x for x in timeline if x[0] < scene_end and x[1] > scene_start]
    if not windows:
        return [(scene_start, scene_end)]
    t = max(scene_start, windows[0][0])
    cur = scene_start
    gaps = []
    cur = scene_start
    for a,b,_ in windows:
        if a - cur >= min_gap:
            gaps.append((cur, min(a, scene_end)))
        cur = max(cur, b)
        if cur >= scene_end:
            break
    if scene_end - cur >= min_gap:
        gaps.append((cur, scene_end))
    # clamp into scene bounds
    out = []
    for g0, g1 in gaps:
        g0 = max(g0, scene_start)
        g1 = min(g1, scene_end)
        if g1 - g0 >= min_gap:
            out.append((g0, g1))
    return out or [(scene_start, scene_end)]
