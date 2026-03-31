# Automation Pipeline
## The Presidents for Little Patriots — Automated Book Generation System

**Author:** Nolan Berg
**Purpose:** Generate a new book in the series with minimal human action required.

---

## Overview

This pipeline automates the most time-consuming steps of book production:

1. **`generate_manuscript.py`** — Uses the Claude or OpenAI API to generate the full manuscript for any president
2. **`generate_images.py`** — Uses the OpenAI image generation API to generate all interior illustrations
3. **`assemble_pdf.py`** — Combines manuscript text and generated images into a print-ready PDF
4. **`run_pipeline.py`** — Master orchestrator: runs all three steps in sequence for a new book

---

## Setup

```bash
pip install -r requirements.txt
```

Set your API keys in a `.env` file (never commit this file):
```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

---

## Quick Start — Generate a New Book

```bash
python run_pipeline.py \
  --number 2 \
  --president "John Adams" \
  --birth-year 1735 \
  --death-year 1826 \
  --term-start 1797 \
  --term-end 1801 \
  --style-ref path/to/master-style-reference.jpg
```

This will:
1. Generate the full manuscript text
2. Generate all interior illustrations
3. Assemble a draft PDF
4. Save everything to `/04_Book_02_John_Adams/`

---

## Human Review Steps (Required)

After the pipeline runs, a human must:
1. Review manuscript for historical accuracy (use `historian-review-template.md`)
2. Review each generated image against `illustration-plan.md` (check for anachronisms)
3. Review the assembled PDF for layout quality
4. Recreate cover title typography in Canva Pro or Affinity Publisher (AI cover text is not print-ready)
5. Complete `kdp-upload-checklist.md` before uploading

---

## File Structure

```
05_Automation/
  README.md               ← this file
  requirements.txt        ← Python dependencies
  run_pipeline.py         ← master orchestrator
  generate_manuscript.py  ← manuscript generation via Claude API
  generate_images.py      ← image generation via OpenAI API
  assemble_pdf.py         ← PDF assembly
  config.py               ← series-wide configuration
  presidents.json         ← database of all 47 presidents with key facts
```

---

Status: READY
