
def clamp(a, lo, hi):
    return max(lo, min(hi, a))

def seconds_to_str(t):
    m = int(t // 60)
    s = t - m*60
    return f"{m:02d}:{s:05.2f}"
