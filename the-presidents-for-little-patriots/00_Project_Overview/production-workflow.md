# Production Workflow
## The Presidents for Little Patriots — Repeatable Book Production Process

**Author:** Nolan Berg
**Series:** The Presidents for Little Patriots
**Version:** 1.0

This workflow governs every book in the series, from research through KDP upload. Follow it in order. Do not skip the historian review. Do not skip the fact-check log. Every book must complete all stages before upload.

---

## Stage 1 — Research & Fact Gathering

**Goal:** Understand the president well enough to write accurately and age-appropriately.

**Actions:**
1. Read 2–3 credible biographical sources (see `historical-accuracy-standard.md` for source hierarchy).
2. Consult the relevant presidential library website or National Archives resources.
3. Review Smithsonian, Library of Congress, or Encyclopedia Americana/Britannica entries.
4. Note birth, death, key offices held, major accomplishments, known controversies, and common myths.
5. List every claim you expect to make in the manuscript and flag uncertain ones.

**Done when:** A `research-brief.md` file exists in the book's folder with all key facts identified, sourced, and flagged.

**Template used:** `research-brief.md` (create fresh for each book)

---

## Stage 2 — Verified Fact Sheet Creation

**Goal:** Establish a clean, verified roster of child-safe facts before writing begins. No guessing.

**Actions:**
1. Organize all research into a `verified-fact-sheet.md`.
2. Assign each fact one of: VERIFIED / NEEDS VERIFICATION / DISPUTED / MYTH — DO NOT USE.
3. Note myths explicitly (e.g., cherry tree for Washington; wooden teeth for Washington).
4. Identify which facts are age-appropriate for 4–6 and which should stay out of the main text.
5. Identify slavery, violence, or other complex topics that belong in the Grown-Up Note only.

**Done when:** `verified-fact-sheet.md` is complete with all major facts categorized.

---

## Stage 3 — Historian Pre-Review (Before Drafting)

**Goal:** Catch historical problems before they enter the manuscript.

**Actions:**
1. Review the `verified-fact-sheet.md` against known myths and disputed claims for the president.
2. Flag any facts that are well-known but poorly sourced (e.g., popular anecdotes).
3. Use `historian-review-template.md` as a checklist even at this early stage.
4. Make a "do not include" list for this president's book.

**Done when:** The `verified-fact-sheet.md` has a pre-review note at the top and the "do not include" list is written.

---

## Stage 4 — Manuscript Drafting

**Goal:** Write a complete, age-appropriate, historically grounded, read-aloud-quality manuscript.

**Actions:**
1. Complete `manuscript-outline.md` first — 24-page structure with one idea per spread.
2. Draft the full manuscript in `manuscript-full.md` using the series voice (see `writing-style-guide.md`).
3. Apply the 24-page architecture from `page-map-template.md`.
4. Keep word count 350–550 words (child-facing text only).
5. Write the Grown-Up Note and Glossary (3 words).
6. No invented quotes. No myths. No unsupported emotional claims.

**Template used:** `manuscript-template.md`

**Done when:** `manuscript-full.md` is complete, proofread for voice/style/accuracy, and the word count is in range.

---

## Stage 5 — Bestseller-Craft Review

**Goal:** Ensure the manuscript applies the craft principles of enduring children's books — not to copy any specific work, but to achieve the same structural and emotional quality.

**Actions:**
1. Read the manuscript aloud. Note where you stumble, rush, or lose rhythm.
2. Check the hook: Does the first line earn the page turn?
3. Check page-turn energy: Does each spread make you want the next?
4. Check text economy: Is every word earning its place?
5. Check emotional warmth: Does the child feel something real by the end?
6. Check re-readability: Is there rhythm that rewards hearing it again?
7. Score each dimension 1–5 in the Bestseller-Craft Check section of `manuscript-full.md`.
8. Revise any dimension rated below 4.

**Done when:** All 6 craft dimensions score 4 or higher.

---

## Stage 6 — Historian Review (Mandatory)

**Goal:** A strict, skeptical review of every factual claim before publication.

**Actions:**
1. Complete the `historian-review.md` file using the `historian-review-template.md`.
2. Review: chronology, factual claims, myths, omissions, simplification risks, art anachronism risks.
3. The review must explicitly state a Final Disposition: APPROVED / APPROVED WITH REVISIONS / REQUIRES REVISION / NOT APPROVED.
4. No book proceeds to art or layout until the historian review reaches APPROVED status.

**Template used:** `historian-review-template.md`

**Done when:** `historian-review.md` shows APPROVED or APPROVED WITH MINOR REVISIONS and all required revisions are documented.

---

## Stage 7 — Revision Based on Historian Feedback

**Goal:** Fix every required revision identified in the historian review.

**Actions:**
1. Address every item in the "Required Revisions" section of `historian-review.md`.
2. Update `manuscript-full.md` with all changes.
3. Update `fact-check-log.md` if claims are added, removed, or changed.
4. Re-submit to Historian Review if any significant factual changes were made (repeat Stage 6 as needed).

**Done when:** All required revisions resolved; historian review updated to APPROVED.

---

## Stage 8 — Final Fact-Check Log Completion

**Goal:** Every factual claim in the final manuscript has a source logged.

**Actions:**
1. Go line-by-line through the final `manuscript-full.md`.
2. Enter every factual claim into `fact-check-log.md` using the table format.
3. Assign each claim: VERIFIED / NEEDS VERIFICATION / DISPUTED / OMITTED.
4. Every claim must have at least one source listed.
5. No claim marked NEEDS VERIFICATION may appear in the published text.

**Template used:** `fact-check-template.md`

**Done when:** All claims in `fact-check-log.md` are VERIFIED or OMITTED; zero NEEDS VERIFICATION entries remain.

---

## Stage 9 — Art Planning

**Goal:** Plan all illustrations before image generation begins.

**Actions:**
1. Complete `page-by-page-layout.md` — every page, text, illustration concept, and design note.
2. Complete `illustration-plan.md` — spread-by-spread art direction with historical notes and anachronism warnings.
3. Review historical clothing, objects, architecture, and flags for the president's era.
4. List approved elements and forbidden anachronisms for each spread.
5. Confirm composition logic (focal point, text area, color palette) for each spread.

**Templates used:** `illustration-brief-template.md`, `page-map-template.md`

**Done when:** `illustration-plan.md` is complete with all spreads detailed and anachronism notes reviewed.

---

## Stage 10 — Image Prompt Generation

**Goal:** Write polished, production-ready prompts for every illustration.

**Actions:**
1. Complete `image-prompts.md` with prompts for: cover, title page vignette, and all interior spreads.
2. Append the Global Master Style Prompt (from `prompt-library.md`) to every prompt.
3. Note for each prompt what to check historically after generation.

**Template used:** `prompt-library.md`

**Done when:** `image-prompts.md` has a complete, polished prompt for every image in the book.

---

## Stage 11 — Image Generation & Historical Art QC

**Goal:** Generate all illustrations using the approved AI tool and verify historical accuracy.

**Actions:**
1. Generate images using the primary recommended tool (see `ai-art-tool-recommendation.md`).
2. For each generated image: check against `illustration-plan.md` for anachronisms, period accuracy, and emotional tone.
3. Use anachronism-removal prompts from `prompt-library.md` to regenerate if needed.
4. Maintain consistent style across all spreads using the Global Master Style Prompt.
5. Save all approved images at 300 DPI minimum, 600 DPI preferred, in the correct color mode.

**Done when:** All images are generated, QC'd for historical accuracy and visual consistency, and saved at print resolution.

---

## Stage 12 — Layout & KDP File Preparation

**Goal:** Assemble the final print-ready PDF interior and cover files.

**Actions:**
1. Build interior in Canva Pro, Adobe InDesign, or Affinity Publisher (see `kdp-specs.md`).
2. Set up document: 8.5 x 8.5 inches + 0.125-inch bleed on all sides.
3. Place all text and images per `page-by-page-layout.md`.
4. Verify safe zone (0.25 inches inside trim) for all critical text and faces.
5. Set up full-wrap cover using KDP spine-width calculator output.
6. Export interior as PDF, cover as PDF. Embed all fonts. Flatten transparencies.

**Done when:** Two production PDFs exist — interior and full-wrap cover — both meeting KDP specs.

---

## Stage 13 — Metadata Preparation

**Goal:** Write complete, optimized Amazon metadata before upload.

**Actions:**
1. Complete `amazon-metadata.md` with: title, subtitle, series name/number, description, BISAC categories, 7 keywords, age range, author bio.
2. Write the book description (200–400 words) with HTML-friendly formatting for Amazon.
3. Verify title entry matches exactly what appears on the cover.

**Template used:** `metadata-template.md`

**Done when:** `amazon-metadata.md` is complete and all fields are ready to paste into KDP.

---

## Stage 14 — KDP Upload

**Goal:** Upload all files to KDP correctly.

**Actions:**
1. Complete the full `kdp-upload-checklist.md` before uploading anything.
2. Upload interior PDF.
3. Upload cover PDF.
4. Enter all metadata.
5. Select categories (2 minimum).
6. Enter 7 keywords.
7. Set age range: 4–6.
8. Set pricing.
9. Choose KDP Select enrollment or wide distribution.

**Template used:** `kdp-upload-checklist.md`

**Done when:** All files uploaded, metadata entered, and book submitted for review.

---

## Stage 15 — Proof Review

**Goal:** Verify the physical book matches expectations before approving for sale.

**Actions:**
1. Order one author proof copy (do NOT approve for sale yet).
2. When proof arrives, review:
   - Bleed accuracy (no white borders on full-bleed pages)
   - Color accuracy vs. screen
   - Spine width and spine text alignment
   - Text legibility at 8.5 x 8.5 inches
   - Image resolution (no pixelation)
   - Font rendering
   - Page count correct
3. Fix any issues in the source files, re-export, re-upload.
4. Order a second proof if significant changes were made.

**Done when:** Physical proof reviewed and approved; no corrections outstanding.

---

## Stage 16 — Launch & Post-Launch

**Goal:** Make the book live and set up for discovery.

**Actions:**
1. Approve book for sale in KDP dashboard.
2. Create or update Amazon Series Page.
3. Update Author Central page with bio and photo.
4. Update "More in the Series" back matter in upcoming volumes to reflect this book's availability.
5. Note launch date for promotional planning.
6. Begin research for the next book in the series.

**Done when:** Book is live on Amazon, series page is updated, and next book's research-brief.md is started.

---

## Where Bestseller-Craft Review Fits

Bestseller-craft review is a **dedicated step (Stage 5)** and is also embedded in:
- `manuscript-template.md` (the craft-check section)
- `manuscript-full.md` (the scoring section at the end)
- `writing-style-guide.md` (the craft principles, always active during drafting)
- `illustration-brief-template.md` (the craft note on every spread)

Craft quality is not optional. It is what separates a good educational book from a book children actually want to hear again.

---

Status: READY
