
from utils.ffmpeg import probe

def load_video_meta(path):
    return probe(path)

def load_storyboard(path):
    # Placeholder: expect a JSON with keys like keywords/must_include per scene ranges
    # Implement if/when you have storyboard assets.
    return None
