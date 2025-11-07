def fit_words_for_duration(seconds):
    # 控制输出长度
    return max(8, int(seconds * 2.5))

def write_visual_desc(plan, duration_sec):
    max_words = fit_words_for_duration(duration_sec)

    # 去重 + 整理
    subjects = sorted(set(plan.get("subjects", [])))
    onscreen = list(dict.fromkeys(plan.get("onscreen_text", [])))  # 去重但保顺序

    # 场景结构
    setting = plan.get("setting", "A wide shot showing the general environment")

    parts = []
    parts.append(setting)

    # 主体描述
    if subjects:
        parts.append("Visible elements include " + ", ".join(subjects) + ".")

    # 屏幕文字
    if onscreen:
        if len(onscreen) == 1:
            parts.append(f"On-screen text reads: “{onscreen[0]}.”")
        else:
            text_summary = "; ".join(onscreen[:2])
            parts.append(f"On-screen text includes: {text_summary}.")

    # 动作（可留空）
    if plan.get("actions"):
        parts.append("The camera moves gently across the scene.")

    # 组装并裁剪长度
    text = " ".join(parts)
    words = text.split()
    if len(words) > max_words:
        text = " ".join(words[:max_words]) + "..."

    return f"[Visual description: {text}]"
