"""
generate_manuscript.py
Generates the full manuscript for a new book in The Presidents for Little Patriots series.
Uses the Anthropic Claude API.

Usage:
    python generate_manuscript.py --number 2 --president "John Adams" \
        --birth-year 1735 --death-year 1826 \
        --term-start 1797 --term-end 1801

Output:
    Creates /04_Book_0N_[Name]/manuscript-full.md
    Creates /04_Book_0N_[Name]/manuscript-outline.md
"""

import os
import sys
import json
import argparse
import re
from pathlib import Path
from dotenv import load_dotenv
import anthropic

load_dotenv()

SERIES_VOICE_PROMPT = """
You are writing for the children's picture book series "The Presidents for Little Patriots" by Nolan Berg.

SERIES VOICE RULES:
- Warm, rhythmic, trustworthy, curious. Never preachy. Never condescending.
- Short declarative sentences. Maximum 15 words per line. 2-3 lines per page typical.
- Read-aloud cadence — sentences should feel good when spoken aloud.
- No invented quotes. Never put words in a historical figure's mouth.
- No unsupported emotional claims ("He felt proud").
- No myths or popular fabrications.
- If uncertain about a fact, omit it.
- Ages 4-6 vocabulary with 3 "big words" per book that go in the glossary.
- Total child-facing main text: 350-550 words.

PAGE ARCHITECTURE (24 pages):
- Pages 1-2: Cover and inside front cover (no text)
- Page 3: Title page
- Page 4: Copyright and dedication
- Pages 5-6: OPENER — hook, introduce the president
- Pages 7-8: EARLY LIFE — where they came from
- Pages 9-10: THE CHALLENGE — what they faced
- Pages 11-12: RISING ACTION — what they did
- Pages 13-14: MAJOR MOMENT 1 — key accomplishment
- Pages 15-16: MAJOR MOMENT 2 — key accomplishment
- Pages 17-18: PEAK — most important role
- Pages 19-20: LEGACY DURING LIFE — what they chose
- Pages 21-22: WHY WE REMEMBER — lasting impact
- Page 22 continued/23: Glossary (3 words) + Grown-Up Note
- Page 24: More in the Series

CRAFT REQUIREMENTS:
- Strong opening hook (first line earns the page turn)
- Page-turn energy on every spread
- Text economy (every word earns its place)
- Emotionally satisfying closing
- Room for illustrations to carry weight — don't over-describe

HISTORICAL ACCURACY:
- Only include well-documented facts
- Flag anything uncertain with [VERIFY] in the output
- Never invent quotes or internal thoughts
- The Grown-Up Note must address any significant historical complexity honestly
  (especially slavery if the president enslaved people)
"""


def load_president_data(president_name: str) -> dict:
    """Load president data from presidents.json if available."""
    data_file = Path(__file__).parent / "presidents.json"
    if data_file.exists():
        with open(data_file) as f:
            presidents = json.load(f)
        for p in presidents:
            if p["name"].lower() == president_name.lower():
                return p
    return {}


def generate_outline(client: anthropic.Anthropic, president: str, number: int,
                     birth_year: int, death_year: int,
                     term_start: int, term_end: int,
                     extra_context: str = "") -> str:
    """Generate a 24-page manuscript outline."""
    print(f"Generating outline for Book #{number}: {president}...")

    prompt = f"""
{SERIES_VOICE_PROMPT}

Generate a 24-page manuscript outline for:
Title: The Presidents for Little Patriots #{number}: {president}
President: {president}
Birth year: {birth_year}, Death year: {death_year}
Presidential term: {term_start}-{term_end}
{extra_context}

For each page/spread, provide:
- Page number(s)
- Beat label
- Key text idea (one sentence)
- Illustration concept (one sentence)
- Pacing note

Format as clean markdown. Be specific and historically grounded.
Do NOT include the cherry tree story for Washington, wooden teeth for Washington,
or any other well-known myths. Flag any uncertain claims with [VERIFY].
"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text


def generate_full_manuscript(client: anthropic.Anthropic, president: str, number: int,
                              birth_year: int, death_year: int,
                              term_start: int, term_end: int,
                              outline: str,
                              extra_context: str = "") -> str:
    """Generate the full manuscript text."""
    print(f"Generating full manuscript for Book #{number}: {president}...")

    prompt = f"""
{SERIES_VOICE_PROMPT}

Using the outline below, write the COMPLETE manuscript for:
Title: The Presidents for Little Patriots #{number}: {president}
Author: Nolan Berg
President: {president}
Birth year: {birth_year}, Death year: {death_year}
Presidential term: {term_start}-{term_end}
{extra_context}

OUTLINE:
{outline}

Write the full manuscript with:
- Page labels (PAGE 3, PAGES 5-6, etc.)
- Exact child-facing text for each page
- [ILLUSTRATION NOTE: brief description] after each page's text
- Dedication on page 4 (from Nolan Berg to the reader)
- Glossary (3 words with age-appropriate definitions)
- Grown-Up Note (150-200 words — honest, warm, addresses any historical complexity
  including slavery if applicable)
- "More in the Series" page

After the manuscript, include a BESTSELLER-CRAFT CHECK scoring these dimensions 1-5:
Hook Strength, Page-Turn Quality, Read-Aloud Quality, Emotional Warmth,
Text Economy, Re-readability.

Flag any uncertain historical claims with [VERIFY].
Total child-facing text should be 350-550 words.
"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text


def save_manuscript(president: str, number: int, outline: str, manuscript: str) -> Path:
    """Save the generated manuscript files."""
    # Create folder name
    name_slug = re.sub(r'[^a-zA-Z0-9]', '_', president)
    folder_name = f"04_Book_{number:02d}_{name_slug}"
    output_dir = Path(__file__).parent.parent / folder_name
    output_dir.mkdir(exist_ok=True)

    outline_path = output_dir / "manuscript-outline.md"
    manuscript_path = output_dir / "manuscript-full.md"

    outline_path.write_text(outline)
    manuscript_path.write_text(manuscript)

    print(f"✅ Outline saved: {outline_path}")
    print(f"✅ Manuscript saved: {manuscript_path}")
    return output_dir


def main():
    parser = argparse.ArgumentParser(
        description="Generate a manuscript for The Presidents for Little Patriots series."
    )
    parser.add_argument("--number", type=int, required=True, help="Book number (e.g. 2)")
    parser.add_argument("--president", type=str, required=True, help="President's full name")
    parser.add_argument("--birth-year", type=int, required=True)
    parser.add_argument("--death-year", type=int, required=True)
    parser.add_argument("--term-start", type=int, required=True)
    parser.add_argument("--term-end", type=int, required=True)
    parser.add_argument("--context", type=str, default="",
                        help="Optional extra context for this president")
    args = parser.parse_args()

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("ERROR: ANTHROPIC_API_KEY not set in environment or .env file")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    # Load any pre-existing data for this president
    extra = load_president_data(args.president)
    extra_context = args.context
    if extra.get("notes"):
        extra_context += "\n" + extra["notes"]

    outline = generate_outline(
        client, args.president, args.number,
        args.birth_year, args.death_year,
        args.term_start, args.term_end,
        extra_context
    )

    manuscript = generate_full_manuscript(
        client, args.president, args.number,
        args.birth_year, args.death_year,
        args.term_start, args.term_end,
        outline, extra_context
    )

    save_manuscript(args.president, args.number, outline, manuscript)

    print("\n⚠️  NEXT STEPS (required before publication):")
    print("  1. Review manuscript against historical-accuracy-standard.md")
    print("  2. Complete historian-review-template.md")
    print("  3. Complete fact-check-template.md")
    print("  4. Run generate_images.py to generate illustrations")


if __name__ == "__main__":
    main()
