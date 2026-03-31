"""
Series-wide configuration for The Presidents for Little Patriots automation pipeline.
"""

SERIES_NAME = "The Presidents for Little Patriots"
AUTHOR_NAME = "Nolan Berg"
TRIM_INCHES = (8.5, 8.5)
BLEED_INCHES = 0.125
SAFE_ZONE_INCHES = 0.25
PAGE_COUNT = 24
TARGET_WORD_COUNT = (350, 550)
TARGET_AGE_MIN = 4
TARGET_AGE_MAX = 6
GLOSSARY_WORD_COUNT = 3

# Image generation settings
IMAGE_SIZE = "1024x1024"   # Square — matches 8.5x8.5 trim
IMAGE_MODEL = "dall-e-3"   # or "gpt-image-1" when available via API
IMAGE_QUALITY = "hd"
IMAGE_STYLE = "natural"    # "natural" gives more realistic results than "vivid"

# PDF assembly settings (points — 1 inch = 72 points)
PAGE_WIDTH_PT = 8.5 * 72    # 612 pt
PAGE_HEIGHT_PT = 8.5 * 72   # 612 pt
BLEED_PT = 0.125 * 72       # 9 pt
MARGIN_PT = 0.5 * 72        # 36 pt — text margin from trim edge

# Font settings
BODY_FONT = "Helvetica"     # Replace with a licensed children's book font for production
BODY_FONT_SIZE = 22         # pt — large for ages 4-6
TITLE_FONT_SIZE = 36        # pt

# Output directories
OUTPUT_BASE = "../"
IMAGES_SUBDIR = "images"
PDF_FILENAME = "interior-draft.pdf"

# Global style prompt — append to every image generation call
GLOBAL_STYLE_PROMPT = (
    "Semi-realistic children's book illustration style, bright saturated colors, "
    "warm natural golden lighting, clean uncluttered background, historically accurate "
    "period clothing and setting, warm approachable facial expression, rich patriotic "
    "palette of blue green red cream and gold, clear focal point, square format 1:1 ratio, "
    "high detail print quality, children's picture book for ages 4-6"
)
