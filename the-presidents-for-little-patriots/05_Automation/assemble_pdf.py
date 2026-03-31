"""
assemble_pdf.py
Assembles generated images and manuscript text into a draft interior PDF for KDP review.

Usage:
    python assemble_pdf.py --number 1 --president "George Washington"

Output:
    /04_Book_01_George_Washington/interior-draft.pdf

Notes:
    - This creates a DRAFT for review. Final production layout should be refined
      in Canva Pro or Affinity Publisher before KDP upload.
    - PDF includes bleed marks and safe-zone guides in draft mode.
    - Text is placed using basic font — replace with licensed children's book font
      for final production.
"""

import os
import re
import sys
import argparse
from pathlib import Path

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Image as RLImage, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.pdfgen import canvas
    from reportlab.lib.utils import ImageReader
except ImportError:
    print("ERROR: reportlab not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    from PIL import Image as PILImage
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

from config import (
    PAGE_WIDTH_PT, PAGE_HEIGHT_PT, BLEED_PT, MARGIN_PT,
    BODY_FONT, BODY_FONT_SIZE, TITLE_FONT_SIZE,
    SERIES_NAME, AUTHOR_NAME
)

# Page size with bleed
PAGE_W = PAGE_WIDTH_PT + (2 * BLEED_PT)
PAGE_H = PAGE_HEIGHT_PT + (2 * BLEED_PT)


def parse_manuscript(manuscript_path: Path) -> dict:
    """Parse the manuscript file into a dict of page -> text blocks."""
    if not manuscript_path.exists():
        print(f"⚠️  Manuscript not found: {manuscript_path}")
        return {}

    content = manuscript_path.read_text()
    pages = {}

    # Extract text blocks by page marker
    # Matches: ## PAGE 3, ## PAGES 5-6, ## PAGES 5–6
    pattern = re.compile(
        r'##\s+PAGES?\s+([\d–\-]+)[^\n]*\n(.*?)(?=##\s+PAGES?\s+|\Z)',
        re.DOTALL | re.IGNORECASE
    )

    for match in pattern.finditer(content):
        page_ref = match.group(1).strip()
        block = match.group(2).strip()

        # Remove illustration notes
        block = re.sub(r'\[ILLUSTRATION NOTE:[^\]]*\]', '', block).strip()
        # Remove markdown formatting
        block = re.sub(r'\*\*(.+?)\*\*', r'\1', block)
        block = re.sub(r'\*(.+?)\*', r'\1', block)

        pages[page_ref] = block

    return pages


def get_image_for_spread(images_dir: Path, spread_index: int) -> Path | None:
    """Find the image file for a given spread index (1-based)."""
    suffixes = [
        "title-vignette",
        "spread01-opener",
        "spread02-earlylife",
        "spread03-challenge",
        "spread04-hardwork",
        "spread05-major-moment-1",
        "spread06-major-moment-2",
        "spread07-peak",
        "spread08-choice",
        "spread09-legacy",
    ]
    if spread_index < 1 or spread_index > len(suffixes):
        return None

    # Look for any image file matching the suffix
    suffix = suffixes[spread_index - 1]
    for ext in [".png", ".jpg", ".jpeg", ".webp"]:
        candidates = list(images_dir.glob(f"*{suffix}*{ext}"))
        if candidates:
            return candidates[0]
    return None


def draw_page(c: canvas.Canvas, page_num: int, text: str,
              image_path: Path | None, book_number: int, president: str):
    """Draw a single page on the canvas."""
    w, h = PAGE_W, PAGE_H

    # Background — cream/off-white for text pages
    c.setFillColor(colors.HexColor("#FDFAF5"))
    c.rect(0, 0, w, h, fill=1, stroke=0)

    # Draw image if available
    if image_path and image_path.exists():
        try:
            img_reader = ImageReader(str(image_path))
            # Full bleed image
            c.drawImage(img_reader, 0, 0, width=w, height=h,
                        preserveAspectRatio=True, mask='auto')
        except Exception as e:
            print(f"  ⚠️  Could not place image {image_path.name}: {e}")

    # Text overlay — place text in lower portion with semi-transparent white background
    if text:
        text_area_h = MARGIN_PT * 4
        text_area_y = BLEED_PT + MARGIN_PT * 0.5

        # White text background box
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.white)
        c.setFillAlpha(0.88)
        c.rect(BLEED_PT + MARGIN_PT * 0.5,
               text_area_y,
               w - (2 * BLEED_PT) - MARGIN_PT,
               text_area_h,
               fill=1, stroke=0)
        c.setFillAlpha(1.0)

        # Text
        c.setFillColor(colors.HexColor("#1A1A2E"))
        c.setFont(BODY_FONT, BODY_FONT_SIZE)

        lines = text.split('\n')
        y_pos = text_area_y + text_area_h - BODY_FONT_SIZE - 8
        for line in lines:
            if line.strip():
                c.drawCentredString(w / 2, y_pos, line.strip())
                y_pos -= BODY_FONT_SIZE * 1.4
            if y_pos < text_area_y + 4:
                break

    # Page number (small, bottom center)
    c.setFillColor(colors.HexColor("#666666"))
    c.setFont(BODY_FONT, 9)
    c.drawCentredString(w / 2, BLEED_PT + 8, str(page_num))

    # Draft watermark
    c.setFillColor(colors.Color(0.8, 0.8, 0.8, alpha=0.3))
    c.setFont("Helvetica-Bold", 48)
    c.saveState()
    c.translate(w / 2, h / 2)
    c.rotate(45)
    c.drawCentredString(0, 0, "DRAFT")
    c.restoreState()

    c.showPage()


def assemble_pdf(book_dir: Path, president: str, book_number: int) -> Path:
    """Assemble the interior PDF."""
    images_dir = book_dir / "images"
    manuscript_path = book_dir / "manuscript-full.md"
    output_path = book_dir / "interior-draft.pdf"

    print(f"\n📄 Assembling interior PDF for Book #{book_number}: {president}")
    print(f"   Book directory: {book_dir}")
    print(f"   Images directory: {images_dir}")

    # Parse manuscript
    page_texts = parse_manuscript(manuscript_path)

    # Set up canvas
    c = canvas.Canvas(str(output_path), pagesize=(PAGE_W, PAGE_H))
    c.setTitle(f"The Presidents for Little Patriots #{book_number}: {president} — DRAFT")
    c.setAuthor(AUTHOR_NAME)

    # Page layout map:
    # Page 1: Cover (no interior content)
    # Page 2: Inside front cover (blank)
    # Page 3: Title page
    # Page 4: Copyright/Dedication
    # Pages 5-6: Spread 1 (opener)
    # Pages 7-8: Spread 2
    # Pages 9-10: Spread 3
    # Pages 11-12: Spread 4
    # Pages 13-14: Spread 5
    # Pages 15-16: Spread 6
    # Pages 17-18: Spread 7
    # Pages 19-20: Spread 8
    # Pages 21-22: Spread 9 (with glossary)
    # Pages 23-24: Back matter

    page_layout = [
        # (page_num, text_key, image_spread_index)
        (1, None, None),        # Inside front cover (cover is separate)
        (2, None, None),        # Inside front cover — blank
        (3, "3", 1),            # Title page — vignette
        (4, "4", None),         # Copyright/Dedication
        (5, "5–6", 2),          # Opener
        (6, None, 2),           # Opener continued (right page, same image)
        (7, "7–8", 3),          # Early life
        (8, None, 3),
        (9, "9–10", 4),         # Challenge
        (10, None, 4),
        (11, "11–12", 5),       # Rising action
        (12, None, 5),
        (13, "13–14", 6),       # Major moment 1
        (14, None, 6),
        (15, "15–16", 7),       # Major moment 2
        (16, None, 7),
        (17, "17–18", 8),       # Peak
        (18, None, 8),
        (19, "19–20", 9),       # Choice
        (20, None, 9),
        (21, "21–22", 10),      # Legacy
        (22, None, 10),
        (23, None, None),       # Glossary/Grown-Up Note
        (24, None, None),       # Back matter
    ]

    for page_num, text_key, image_idx in page_layout:
        text = page_texts.get(text_key, "") if text_key else ""
        image_path = get_image_for_spread(images_dir, image_idx) if image_idx else None

        if image_path:
            print(f"  Page {page_num}: using {image_path.name}")
        else:
            print(f"  Page {page_num}: no image")

        draw_page(c, page_num, text, image_path, book_number, president)

    c.save()
    print(f"\n✅ Draft PDF saved: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Assemble draft interior PDF for a Presidents for Little Patriots book."
    )
    parser.add_argument("--number", type=int, required=True)
    parser.add_argument("--president", type=str, required=True)
    args = parser.parse_args()

    name_slug = re.sub(r'[^a-zA-Z0-9]', '_', args.president)
    book_dir = Path(__file__).parent.parent / f"04_Book_{args.number:02d}_{name_slug}"

    if not book_dir.exists():
        print(f"ERROR: Book directory not found: {book_dir}")
        print("Run generate_manuscript.py first.")
        sys.exit(1)

    output = assemble_pdf(book_dir, args.president, args.number)

    print("\n⚠️  NEXT STEPS:")
    print("  1. Open the draft PDF and review all pages")
    print("  2. Refine layout in Canva Pro or Affinity Publisher")
    print("  3. Replace draft fonts with licensed children's book fonts")
    print("  4. Export final print-ready PDF (8.75 x 8.75 with bleed, fonts embedded)")
    print("  5. Build full-wrap cover PDF (separate from interior)")
    print("  6. Complete kdp-upload-checklist.md before uploading")


if __name__ == "__main__":
    main()
