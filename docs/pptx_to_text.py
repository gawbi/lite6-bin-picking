"""Dump every slide's text, tables and notes from .pptx files to docs/text/<name>.txt."""
import sys
from pathlib import Path
from pptx import Presentation

out_dir = Path(__file__).with_name("text")
for path in map(Path, sys.argv[1:]):
    lines = []
    for number, slide in enumerate(Presentation(path).slides, 1):
        lines.append(f"\n===== slide {number} =====")
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                lines.append(shape.text_frame.text.strip())
            if getattr(shape, "has_table", False) and shape.has_table:
                for row in shape.table.rows:
                    lines.append(" | ".join(cell.text.strip() for cell in row.cells))
            if shape.shape_type == 13:
                lines.append(f"[image: {shape.name}]")
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            lines.append("[notes] " + slide.notes_slide.notes_text_frame.text.strip())
    (out_dir / (path.stem + ".txt")).write_text("\n".join(lines))
    print(path.name, len(Presentation(path).slides), "slides")
