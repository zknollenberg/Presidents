"""
generate_images.py
Generates all interior illustrations for a book using the OpenAI image generation API.

Usage:
    python generate_images.py --number 1 --president "George Washington" \
        --style-ref path/to/master-style-reference.jpg

Output:
    Saves all approved images to /04_Book_0N_[Name]/images/
    Prints a QC checklist after generation.
"""

import os
import sys
import re
import json
import time
import argparse
import base64
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

try:
    from openai import OpenAI
except ImportError:
    print("ERROR: openai package not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

from config import GLOBAL_STYLE_PROMPT, IMAGE_MODEL, IMAGE_SIZE, IMAGE_QUALITY


# ── Spread definitions ────────────────────────────────────────────────────────
# Each entry: (filename_suffix, pages_label, prompt_template)
# Use {president} as a placeholder for the president's name.

SPREAD_PROMPTS = [
    (
        "title-vignette",
        "Page 3 — Title Page Vignette",
        "Small elegant title page vignette for a children's history book, a quill pen resting "
        "diagonally on aged parchment paper with a red wax seal, small inkwell beside the quill, "
        "warm golden candlelight quality, cream and gold color palette, soft vignette edges fading "
        "to white, centered composition, no text visible in the image, 18th century American "
        "colonial aesthetic, simple dignified minimal. {style}"
    ),
    (
        "spread01-opener",
        "Pages 5–6 — Opener",
        "{president} standing tall in an open American landscape appropriate to their era, "
        "wearing historically accurate period clothing, warm determined expression, rolling "
        "countryside in background, late afternoon golden light, clear single focal point, "
        "no other figures, warm inviting introduction. {style}"
    ),
    (
        "spread02-earlylife",
        "Pages 7–8 — Early Life",
        "Young {president} in their early life before their presidency, civilian period clothing "
        "appropriate to their era, engaged in a historically documented early-life activity, "
        "curious energetic youthful expression, appropriate period setting, warm afternoon light. "
        "{style}"
    ),
    (
        "spread03-challenge",
        "Pages 9–10 — The Challenge / Called to Serve",
        "{president} at the moment they accepted a great responsibility or challenge, "
        "period-accurate setting (governmental, military, or civic), expression of solemn "
        "acceptance, historically accurate period clothing, dignified moment. {style}"
    ),
    (
        "spread04-hardwork",
        "Pages 11–12 — Rising Action / Hard Work",
        "{president} working through a difficult moment or challenge in their service to the "
        "country, historically accurate setting, period-accurate clothing, expression of "
        "determined perseverance, warm but serious mood. {style}"
    ),
    (
        "spread05-major-moment-1",
        "Pages 13–14 — Major Accomplishment 1",
        "{president} at their first major historical accomplishment, period-accurate setting "
        "and clothing, historically documented scene, expression of focused leadership, "
        "warm rich colors, clear focal point. {style}"
    ),
    (
        "spread06-major-moment-2",
        "Pages 15–16 — Major Accomplishment 2",
        "{president} at their second major historical accomplishment or a moment of victory "
        "or achievement, period-accurate setting and clothing, warm positive mood, "
        "bright open composition. {style}"
    ),
    (
        "spread07-peak",
        "Pages 17–18 — Peak Role / Most Important Moment",
        "{president} at the peak of their role or most historically significant moment, "
        "period-accurate formal setting, historically accurate clothing, expression of "
        "solemn responsibility and dignity, the mood is historic and human simultaneously. {style}"
    ),
    (
        "spread08-choice",
        "Pages 19–20 — Legacy During Life / What They Chose",
        "{president} making or having made their most important personal choice in service "
        "to democracy, peaceful dignified setting, period-accurate civilian clothing, "
        "expression of calm and purpose, warm afternoon light. {style}"
    ),
    (
        "spread09-legacy",
        "Pages 21–22 — Why We Remember",
        "A visual bridge between the historical era of {president} and the present day, "
        "showing how their legacy lives on, warm colors, child-accessible imagery, "
        "wonder and connection, the mood is continuity and quiet awe. {style}"
    ),
]


def encode_image_for_reference(image_path: str) -> str:
    """Encode a local image as base64 for use as a style reference."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def build_prompt(template: str, president: str, style_note: str = "") -> str:
    """Fill in the prompt template."""
    style = GLOBAL_STYLE_PROMPT
    if style_note:
        style = f"{style_note} {style}"
    return template.format(president=president, style=style)


def generate_image(client: OpenAI, prompt: str, output_path: Path,
                   retries: int = 3) -> bool:
    """Generate one image and save it."""
    for attempt in range(retries):
        try:
            response = client.images.generate(
                model=IMAGE_MODEL,
                prompt=prompt,
                size=IMAGE_SIZE,
                quality=IMAGE_QUALITY,
                n=1,
                response_format="url",
            )
            image_url = response.data[0].url

            # Download the image
            import urllib.request
            urllib.request.urlretrieve(image_url, output_path)

            # Verify it saved
            if output_path.exists() and output_path.stat().st_size > 0:
                print(f"  ✅ Saved: {output_path.name}")
                return True
            else:
                print(f"  ⚠️  File empty on attempt {attempt + 1}")

        except Exception as e:
            wait = 2 ** attempt
            print(f"  ⚠️  Attempt {attempt + 1} failed: {e}. Retrying in {wait}s...")
            time.sleep(wait)

    print(f"  ❌ Failed after {retries} attempts: {output_path.name}")
    return False


def save_generation_log(output_dir: Path, results: list):
    """Save a log of what was generated and what needs QC."""
    log_path = output_dir / "image-generation-log.md"
    lines = [
        "# Image Generation Log\n",
        f"Generated: {len([r for r in results if r['success']])} of {len(results)} images\n\n",
        "## QC Checklist\n",
        "Review each image against `illustration-plan.md` before approving.\n\n",
    ]
    for r in results:
        status = "✅" if r["success"] else "❌"
        lines.append(f"### {status} {r['label']}\n")
        lines.append(f"- File: `{r['filename']}`\n")
        lines.append(f"- Status: {'GENERATED — needs QC review' if r['success'] else 'FAILED — regenerate manually'}\n")
        lines.append(f"- QC checks:\n")
        lines.append(f"  - [ ] No anachronistic elements\n")
        lines.append(f"  - [ ] Clothing is period-accurate\n")
        lines.append(f"  - [ ] Flag (if visible) is correct for the depicted year\n")
        lines.append(f"  - [ ] Emotional tone matches illustration-plan.md\n")
        lines.append(f"  - [ ] Style matches the series master reference\n")
        lines.append(f"  - [ ] Image is 300 DPI or can be upscaled\n\n")

    log_path.write_text("".join(lines))
    print(f"\n📋 QC checklist saved: {log_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate interior illustrations for a Presidents for Little Patriots book."
    )
    parser.add_argument("--number", type=int, required=True, help="Book number (e.g. 1)")
    parser.add_argument("--president", type=str, required=True, help="President full name")
    parser.add_argument("--style-ref", type=str, default=None,
                        help="Path to master style reference image (approved cover)")
    parser.add_argument("--spreads", type=str, default="all",
                        help="Comma-separated spread suffixes to generate, or 'all'")
    args = parser.parse_args()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("ERROR: OPENAI_API_KEY not set in environment or .env file")
        sys.exit(1)

    client = OpenAI(api_key=api_key)

    # Determine output directory
    name_slug = re.sub(r'[^a-zA-Z0-9]', '_', args.president)
    book_dir = Path(__file__).parent.parent / f"04_Book_{args.number:02d}_{name_slug}"
    images_dir = book_dir / "images"
    images_dir.mkdir(parents=True, exist_ok=True)

    # Style note from reference image
    style_note = ""
    if args.style_ref and Path(args.style_ref).exists():
        print(f"Using style reference: {args.style_ref}")
        style_note = (
            "Match the visual style of the approved series cover: semi-realistic illustration, "
            "bright saturated colors, warm natural lighting, clean period-accurate setting, "
            "ribbon/banner composition aesthetic,"
        )

    # Filter spreads if requested
    spreads_to_generate = SPREAD_PROMPTS
    if args.spreads != "all":
        requested = [s.strip() for s in args.spreads.split(",")]
        spreads_to_generate = [s for s in SPREAD_PROMPTS if s[0] in requested]

    print(f"\n🎨 Generating {len(spreads_to_generate)} images for Book #{args.number}: {args.president}")
    print(f"   Output directory: {images_dir}\n")

    results = []
    for suffix, label, template in spreads_to_generate:
        filename = f"book{args.number:02d}-{suffix}.png"
        output_path = images_dir / filename
        prompt = build_prompt(template, args.president, style_note)

        print(f"Generating: {label}")
        print(f"  Prompt: {prompt[:120]}...")
        success = generate_image(client, prompt, output_path)

        results.append({
            "success": success,
            "label": label,
            "filename": filename,
            "suffix": suffix,
        })

        # Brief pause between API calls to avoid rate limiting
        time.sleep(2)

    # Summary
    succeeded = sum(1 for r in results if r["success"])
    print(f"\n{'='*50}")
    print(f"Generation complete: {succeeded}/{len(results)} images saved")
    print(f"Images saved to: {images_dir}")

    save_generation_log(book_dir, results)

    if succeeded < len(results):
        print("\n⚠️  Some images failed. Regenerate failed images manually using prompts in image-prompts.md")

    print("\n⚠️  NEXT STEPS:")
    print("  1. Review each image against illustration-plan.md for anachronisms")
    print("  2. Check QC checklist in image-generation-log.md")
    print("  3. Regenerate any images that fail QC")
    print("  4. Run assemble_pdf.py to build the draft interior PDF")


if __name__ == "__main__":
    main()
