
import ffmpeg

def probe(path):
    meta = ffmpeg.probe(path)
    fmt = meta.get('format', {})
    streams = meta.get('streams', [])
    vstreams = [s for s in streams if s.get('codec_type') == 'video']
    astreams = [s for s in streams if s.get('codec_type') == 'audio']
    duration = float(fmt.get('duration', 0.0))
    fps = None
    if vstreams:
        r = vstreams[0].get('avg_frame_rate', '0/0')
        num, den = r.split('/')
        fps = float(num) / float(den) if den != '0' else None
        width = vstreams[0].get('width')
        height = vstreams[0].get('height')
    else:
        width = height = None
    return {
        "duration": duration,
        "fps": fps,
        "width": width,
        "height": height,
        "has_audio": bool(astreams),
    }
