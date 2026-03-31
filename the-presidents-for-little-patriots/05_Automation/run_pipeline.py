"""
run_pipeline.py
Master orchestrator for The Presidents for Little Patriots book generation pipeline.

Runs the full pipeline for a new book:
  1. generate_manuscript.py  — generates manuscript via Claude API
  2. generate_images.py      — generates illustrations via OpenAI API
  3. assemble_pdf.py         — assembles draft interior PDF

Usage:
    python run_pipeline.py \
        --number 2 \
        --president "John Adams" \
        --birth-year 1735 \
        --death-year 1826 \
        --term-start 1797 \
        --term-end 1801 \
        --style-ref ../03_Art_System/master-style-reference.jpg

    # Skip steps you've already done:
    python run_pipeline.py --number 2 --president "John Adams" \
        --birth-year 1735 --death-year 1826 \
        --term-start 1797 --term-end 1801 \
        --skip-manuscript --skip-images

Minimum human action required:
    After this script completes, a human must:
    1. Review manuscript for historical accuracy
    2. Run historian review (historian-review-template.md)
    3. QC each generated image against illustration-plan.md
    4. Rebuild cover title typography in Canva Pro / Affinity Publisher
    5. Export final print-ready PDFs
    6. Complete kdp-upload-checklist.md
    7. Upload to KDP
"""

import os
import sys
import re
import argparse
import subprocess
import time
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def check_env():
    """Verify required API keys are set."""
    missing = []
    if not os.getenv("ANTHROPIC_API_KEY"):
        missing.append("ANTHROPIC_API_KEY")
    if not os.getenv("OPENAI_API_KEY"):
        missing.append("OPENAI_API_KEY")
    if missing:
        print(f"ERROR: Missing environment variables: {', '.join(missing)}")
        print("Set them in a .env file in this directory.")
        sys.exit(1)


def run_step(step_name: str, cmd: list, cwd: Path) -> bool:
    """Run a pipeline step and return success/failure."""
    print(f"\n{'='*60}")
    print(f"STEP: {step_name}")
    print(f"{'='*60}")
    print(f"Command: {' '.join(cmd)}\n")

    result = subprocess.run(cmd, cwd=cwd, capture_output=False)
    if result.returncode != 0:
        print(f"\n❌ {step_name} failed (exit code {result.returncode})")
        return False
    print(f"\n✅ {step_name} complete")
    return True


def print_human_review_checklist(president: str, number: int, book_dir: Path):
    """Print the required human review steps after pipeline completion."""
    print(f"\n{'='*60}")
    print("PIPELINE COMPLETE — REQUIRED HUMAN REVIEW STEPS")
    print(f"{'='*60}")
    print(f"\nBook: The Presidents for Little Patriots #{number}: {president}")
    print(f"Directory: {book_dir}\n")
    print("Before this book can be uploaded to KDP, a human must complete:")
    print()
    print("MANUSCRIPT REVIEW:")
    print("  [ ] 1. Read full manuscript — check voice, rhythm, age-appropriateness")
    print("  [ ] 2. Complete historian-review-template.md for this president")
    print("  [ ] 3. Complete fact-check-template.md — every claim needs a source")
    print("  [ ] 4. Resolve any [VERIFY] flags in the manuscript")
    print("  [ ] 5. Check Grown-Up Note addresses slavery if applicable")
    print()
    print("IMAGE REVIEW:")
    print("  [ ] 6. Review each generated image against illustration-plan.md")
    print("  [ ] 7. Check image-generation-log.md QC checklist")
    print("  [ ] 8. Verify no anachronistic flags, clothing, or objects")
    print("  [ ] 9. Regenerate any images that fail QC")
    print()
    print("LAYOUT & COVER:")
    print("  [ ] 10. Review interior-draft.pdf for layout quality")
    print("  [ ] 11. Recreate cover title typography in Canva Pro or Affinity Publisher")
    print("         (AI-generated cover text is not print-ready — rebuild with real fonts)")
    print("  [ ] 12. Export final print-ready interior PDF (8.75x8.75 with bleed)")
    print("  [ ] 13. Export full-wrap cover PDF")
    print()
    print("KDP UPLOAD:")
    print("  [ ] 14. Complete 02_Templates/kdp-upload-checklist.md")
    print("  [ ] 15. Enter all metadata from amazon-metadata.md into KDP")
    print("  [ ] 16. Upload PDFs to KDP")
    print("  [ ] 17. Order author proof — do NOT approve for sale yet")
    print("  [ ] 18. Review physical proof, then approve for sale")
    print()
    print("Estimated time from pipeline completion to KDP upload: 2–4 hours human review")
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Run the full book generation pipeline for The Presidents for Little Patriots."
    )
    parser.add_argument("--number", type=int, required=True, help="Book number (e.g. 2)")
    parser.add_argument("--president", type=str, required=True, help="President full name")
    parser.add_argument("--birth-year", type=int, required=True)
    parser.add_argument("--death-year", type=int, required=True)
    parser.add_argument("--term-start", type=int, required=True)
    parser.add_argument("--term-end", type=int, required=True)
    parser.add_argument("--style-ref", type=str, default=None,
                        help="Path to master style reference image")
    parser.add_argument("--context", type=str, default="",
                        help="Extra historical context for manuscript generation")
    parser.add_argument("--skip-manuscript", action="store_true",
                        help="Skip manuscript generation (use existing)")
    parser.add_argument("--skip-images", action="store_true",
                        help="Skip image generation (use existing)")
    parser.add_argument("--skip-pdf", action="store_true",
                        help="Skip PDF assembly")
    args = parser.parse_args()

    check_env()

    script_dir = Path(__file__).parent
    name_slug = re.sub(r'[^a-zA-Z0-9]', '_', args.president)
    book_dir = script_dir.parent / f"04_Book_{args.number:02d}_{name_slug}"

    print(f"\n🇺🇸 The Presidents for Little Patriots — Book Generation Pipeline")
    print(f"   Book #{args.number}: {args.president}")
    print(f"   Output: {book_dir}\n")

    start_time = time.time()
    steps_completed = 0
    steps_failed = 0

    # Step 1: Generate manuscript
    if not args.skip_manuscript:
        cmd = [
            sys.executable, "generate_manuscript.py",
            "--number", str(args.number),
            "--president", args.president,
            "--birth-year", str(args.birth_year),
            "--death-year", str(args.death_year),
            "--term-start", str(args.term_start),
            "--term-end", str(args.term_end),
        ]
        if args.context:
            cmd += ["--context", args.context]

        if run_step("Generate Manuscript", cmd, script_dir):
            steps_completed += 1
        else:
            steps_failed += 1
            print("⚠️  Manuscript generation failed. Check API keys and try again.")
    else:
        print("\n⏭️  Skipping manuscript generation (--skip-manuscript)")

    # Step 2: Generate images
    if not args.skip_images:
        cmd = [
            sys.executable, "generate_images.py",
            "--number", str(args.number),
            "--president", args.president,
        ]
        if args.style_ref:
            cmd += ["--style-ref", args.style_ref]

        if run_step("Generate Images", cmd, script_dir):
            steps_completed += 1
        else:
            steps_failed += 1
            print("⚠️  Image generation failed. Check OpenAI API key and try again.")
    else:
        print("\n⏭️  Skipping image generation (--skip-images)")

    # Step 3: Assemble PDF
    if not args.skip_pdf:
        cmd = [
            sys.executable, "assemble_pdf.py",
            "--number", str(args.number),
            "--president", args.president,
        ]
        if run_step("Assemble Draft PDF", cmd, script_dir):
            steps_completed += 1
        else:
            steps_failed += 1
    else:
        print("\n⏭️  Skipping PDF assembly (--skip-pdf)")

    elapsed = time.time() - start_time
    print(f"\n⏱️  Pipeline completed in {elapsed:.0f} seconds")
    print(f"   Steps completed: {steps_completed}")
    if steps_failed:
        print(f"   Steps failed: {steps_failed}")

    print_human_review_checklist(args.president, args.number, book_dir)


if __name__ == "__main__":
    main()
