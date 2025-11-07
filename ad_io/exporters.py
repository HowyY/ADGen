
from docx import Document

def export_docx(items, out_path="AD Transcript (auto).docx"):
    doc = Document()
    for it in items:
        scene_idx = it.get("scene_idx", 0)
        s, e = it.get("time", (None, None))
        if s is not None and e is not None:
            doc.add_paragraph(f"Scene {scene_idx}  ({s:.2f}s – {e:.2f}s)")

        narration = it.get("narration")
        if narration:
            doc.add_paragraph(f"Narrator: {narration}")

        visual = it.get("visual")
        if visual:
            doc.add_paragraph(visual)

        doc.add_paragraph("")  # spacing
    doc.save(out_path)
    return out_path
