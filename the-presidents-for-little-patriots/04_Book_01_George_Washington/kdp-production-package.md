# KDP Production Package — Book 1: George Washington
## The Presidents for Little Patriots #1: George Washington

**Author:** Nolan Berg
**Date:** 2026-03-31
**Version:** 1.0

---

## Book Details

| Field | Value |
|---|---|
| Title | The Presidents for Little Patriots #1: George Washington |
| Subtitle | The First Leader of a Brand-New Nation *(recommended — confirm in subtitle-options.md)* |
| Author | Nolan Berg |
| Series | The Presidents for Little Patriots |
| Series Number | 1 |
| Trim Size | 8.5 × 8.5 inches |
| Page Count | 24 |
| Interior | Full bleed color |
| Cover | Full wrap, full bleed color |
| Bleed | 0.125 inches all sides |
| Safe Zone | 0.25 inches from trim on all sides |
| Target Audience | Ages 4–6 |
| Platform | Amazon KDP |

---

## What Is Complete Now

| Asset | File | Status |
|---|---|---|
| Series bible | `01_Series_Bible/series-bible.md` | ✅ COMPLETE |
| Writing style guide | `01_Series_Bible/writing-style-guide.md` | ✅ COMPLETE |
| Historical accuracy standard | `01_Series_Bible/historical-accuracy-standard.md` | ✅ COMPLETE |
| Age 4–6 guidelines | `01_Series_Bible/age-4-6-guidelines.md` | ✅ COMPLETE |
| KDP specs | `01_Series_Bible/kdp-specs.md` | ✅ COMPLETE |
| Research brief | `04_Book_01.../research-brief.md` | ✅ COMPLETE |
| Verified fact sheet | `04_Book_01.../verified-fact-sheet.md` | ✅ COMPLETE |
| Concept document | `04_Book_01.../concept.md` | ✅ COMPLETE |
| Manuscript outline | `04_Book_01.../manuscript-outline.md` | ✅ COMPLETE |
| Full manuscript (text) | `04_Book_01.../manuscript-full.md` | ✅ COMPLETE |
| Page-by-page layout plan | `04_Book_01.../page-by-page-layout.md` | ✅ COMPLETE |
| Illustration plan | `04_Book_01.../illustration-plan.md` | ✅ COMPLETE |
| Image prompts | `04_Book_01.../image-prompts.md` | ✅ COMPLETE — 11 prompts ready |
| Cover copy | `04_Book_01.../cover-copy.md` | ✅ COMPLETE |
| Subtitle options | `04_Book_01.../subtitle-options.md` | ✅ COMPLETE |
| Amazon metadata | `04_Book_01.../amazon-metadata.md` | ✅ COMPLETE |
| Grown-up note | `04_Book_01.../grown-up-note.md` | ✅ COMPLETE |
| Glossary | `04_Book_01.../glossary.md` | ✅ COMPLETE |
| Fact-check log | `04_Book_01.../fact-check-log.md` | ✅ COMPLETE |
| Historian review | `04_Book_01.../historian-review.md` | ✅ APPROVED WITH MINOR REVISIONS |
| Art direction bible | `03_Art_System/art-direction-bible.md` | ✅ COMPLETE |
| AI tool recommendation | `03_Art_System/ai-art-tool-recommendation.md` | ✅ COMPLETE |
| Prompt library | `03_Art_System/prompt-library.md` | ✅ COMPLETE |
| Visual consistency rules | `03_Art_System/visual-consistency-rules.md` | ✅ COMPLETE |
| Automation pipeline | `05_Automation/` | ✅ COMPLETE |
| Cover illustration | *(approved cover image exists)* | ✅ COMPLETE — use as master style reference |

**Historian Review Status:** APPROVED WITH MINOR REVISIONS
- One layout note (FC-017): paraphrased Farewell Address sentiment must be formatted as paraphrase, not direct quote. No text changes required — layout designer must preserve italics, no quotation marks.

---

## What Still Needs: Image Generation

11 images total. 1 already approved (cover). 10 remaining:

| # | Image | Prompt Location | Status |
|---|---|---|---|
| 1 | Front cover | `image-prompts.md` — Prompt 1 | ✅ DONE — approved cover image |
| 2 | Title page vignette | `image-prompts.md` — Prompt 2 | ⏳ PENDING |
| 3 | Opener spread (pp. 5–6) | `image-prompts.md` — Prompt 3 | ⏳ PENDING |
| 4 | Early life / surveyor (pp. 7–8) | `image-prompts.md` — Prompt 4 | ⏳ PENDING |
| 5 | Appointed commander (pp. 9–10) | `image-prompts.md` — Prompt 5 | ⏳ PENDING |
| 6 | Valley Forge (pp. 11–12) | `image-prompts.md` — Prompt 6 | ⏳ PENDING |
| 7 | Crossing the Delaware (pp. 13–14) | `image-prompts.md` — Prompt 7 | ⏳ PENDING |
| 8 | Victory (pp. 15–16) | `image-prompts.md` — Prompt 8 | ⏳ PENDING |
| 9 | Inauguration (pp. 17–18) | `image-prompts.md` — Prompt 9 | ⏳ PENDING |
| 10 | Going home / Mount Vernon (pp. 19–20) | `image-prompts.md` — Prompt 10 | ⏳ PENDING |
| 11 | Legacy / coin (pp. 21–22) | `image-prompts.md` — Prompt 11 | ⏳ PENDING |

**Recommended tool:** OpenAI image generation API (gpt-image-1) — see `05_Automation/generate_images.py`
**Style anchor:** Use approved cover image as style reference in every generation call.

---

## What Still Needs: Layout

The layout process assembles text and images into print-ready PDFs.

**Recommended approach:** Use the automation pipeline (`05_Automation/assemble_pdf.py`) to generate an initial draft PDF, then review and refine in Canva Pro or Affinity Publisher.

**Layout steps:**
1. Generate all 10 remaining images (see above)
2. Run `assemble_pdf.py` to create a draft PDF
3. Review draft: check bleed, safe zone, text placement, image quality
4. Refine in Canva Pro or Affinity Publisher if needed
5. Export final interior PDF (8.75 × 8.75 with bleed, fonts embedded)
6. Build cover PDF using KDP spine calculator

**Cover layout note:** The cover illustration is complete. The title typography (ribbon banners) must be recreated in design software at high resolution — the AI-generated cover text is not print-ready; you need a vector or high-res design file with real fonts for KDP.

---

## What Still Needs: External Verification

All major manuscript claims are VERIFIED in the fact-check log. The following item requires layout-level confirmation:

- **FC-017:** Confirm in final layout that the paraphrased Farewell Address sentiment (pp. 19–20) is italicized and has NO quotation marks or direct-quote attribution.

No text-level changes required.

---

## Final Execution Checklist

The shortest path from here to KDP upload:

1. ☐ **Run image generation pipeline** — `python 05_Automation/generate_images.py --book 1 --president "George Washington"` — generates all 10 remaining interior images using OpenAI API
2. ☐ **Review generated images** — check each against `illustration-plan.md` for anachronisms and style consistency; regenerate any that fail
3. ☐ **Save approved images** — save all at 300 DPI minimum to `/04_Book_01_George_Washington/images/`
4. ☐ **Run PDF assembly pipeline** — `python 05_Automation/assemble_pdf.py --book 1` — generates draft interior PDF
5. ☐ **Review draft PDF** — check page order, text placement, bleed, safe zone, image quality
6. ☐ **Recreate cover title typography in design software** — use approved cover illustration + add real vector title text in Canva Pro or Affinity Publisher to get print-ready cover
7. ☐ **Export final interior PDF** — 8.75 × 8.75 inches (with bleed), fonts embedded, 300 DPI images, PDF/X-1a preferred
8. ☐ **Calculate spine width** — use KDP spine width calculator; approximately 0.08–0.1 inches for 24 pages on white paper
9. ☐ **Export final cover PDF** — full wrap (back + spine + front), bleed added, barcode zone clear
10. ☐ **Complete KDP upload checklist** — `02_Templates/kdp-upload-checklist.md`
11. ☐ **Upload to KDP** — interior PDF, cover PDF, all metadata from `amazon-metadata.md`
12. ☐ **Order author proof** — physical copy; do NOT approve for sale yet
13. ☐ **Review proof** — check color, bleed, spine, text legibility, image resolution
14. ☐ **Approve for sale** — once proof passes review

---

## NEXT ACTIONS

The shortest practical path to KDP upload, in order:

1. **Generate interior images** using `05_Automation/generate_images.py` (or manually via ChatGPT using prompts in `image-prompts.md`)
2. **Review and approve all images** against `illustration-plan.md`
3. **Assemble PDF** using `05_Automation/assemble_pdf.py` or manually in Canva Pro
4. **Build print-ready cover** — add vector title typography to the approved cover illustration in Canva Pro or Affinity Publisher
5. **Upload to KDP** using completed checklist
6. **Order and review proof**
7. **Approve and launch**

---

Status: READY
