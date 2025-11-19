
import argparse, os
from ad_io.loaders import load_video_meta
from video.scenes import detect_scenes
from video.keyframes import sample_keyframes
from vision.detect import detect_objects
from vision.ocr import read_text
from nlp.align import load_subs, find_gaps
from nlp.planner import plan_description
from nlp.writer import write_visual_desc
from ad_io.exporters import export_docx
import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

def analyze_scene(frames):
    subjects = set()
    texts = []
    for t, frame in frames[:10]:  # 多取几帧
        for obj in detect_objects(frame):
            if obj["conf"] >= 0.25:   # 放宽置信度
                subjects.add(obj["cls"])
        txt = read_text(frame)
        if txt:
            texts.append(txt)

    # 场景推理更细一点
    if 'person' in subjects:
        setting = 'A research lab where people are working with equipment'
    elif any(x in subjects for x in ['fish', 'coral', 'sea']):
        setting = 'An underwater marine environment'
    elif any(x in subjects for x in ['car', 'truck']):
        setting = 'An outdoor scene with vehicles'
    else:
        setting = 'A wide shot showing general environment'

    actions = []
    plan = {
        "setting": setting,
        "subjects": sorted(list(subjects))[:10],
        "actions": actions,
        "onscreen_text": texts[:3]
    }
    return plan

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--video', required=True, help='Path to video')
    ap.add_argument('--srt', default=None, help='Optional subtitles (.srt)')
    ap.add_argument('--out', default='AD Transcript (auto).docx', help='Output DOCX path')
    ap.add_argument('--dump', default='', help='Dump debug artifacts to this folder')

    args = ap.parse_args()

    scenes = detect_scenes(args.video, threshold=27.0, min_scene_len=12)
    subs = load_subs(args.srt) if args.srt and os.path.exists(args.srt) else []

    outputs = []
    for i, (s, e) in enumerate(scenes, 1):
        if args.dump:
            import os, cv2, json, numpy as np
            d = os.path.join(args.dump, f"scene_{i:03d}")
            os.makedirs(d, exist_ok=True)
            # 保存首帧图
            if frames:
                cv2.imwrite(os.path.join(d, "keyframe.jpg"), frames[0][1])
            # 保存 OCR
            with open(os.path.join(d, "ocr.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(plan["onscreen_text"]))
            # 保存结构化信息
            with open(os.path.join(d, "scene.json"), "w", encoding="utf-8") as f:
                json.dump({"time": [s, e], **plan, "gap": gap}, f, ensure_ascii=False, indent=2)

        frames = sample_keyframes(args.video, s, e, every_sec=0.5)
        plan = analyze_scene(frames)
        # narration window: prefer subtitle gaps
        gaps = find_gaps(subs, s, e, min_gap=1.0) if subs else [(s, e)]
        gap = max(gaps, key=lambda g: g[1]-g[0]) if gaps else (s, e)
        vis = write_visual_desc(plan, duration_sec=(gap[1]-gap[0]))
        outputs.append({
            "scene_idx": i,
            "time": (s, e),
            "narration": "",  # keep for future narrator lines
            "visual": vis
        })
        

    path = export_docx(outputs, out_path=args.out)
    print("Exported:", path)

if __name__ == '__main__':
    main()
