# The Presidents for Little Patriots — Project README

**Author:** Z. C. Knollenberg
**Series:** The Presidents for Little Patriots
**Format:** Amazon KDP premium color paperback, 8.5 x 8.5 inches, 24 pages
**Audience:** Ages 4–6
**Scope:** 47 books, one per U.S. president, numbered chronologically (#1 through #47)

---

## What This Project Is

*The Presidents for Little Patriots* is a self-published Amazon KDP children's picture-book series covering all 47 U.S. presidents. Each book is a standalone picture book written for children ages 4–6, introducing one president through simple, warm, read-aloud prose paired with full-color illustrations. The series is designed to be collected, gifted, used in classrooms and homeschool settings, and read aloud by parents, grandparents, and teachers to young children who are beginning to understand their country's story.

Every book in the series shares the same format, voice, art style, and production system. The series is historian-reviewed, KDP-optimized, and built on craft principles drawn from enduring children's picture-book bestsellers — not in imitation of any specific author's work, but by extracting the structural and craft principles that make those books last.

This README is the operator document for the entire project. It describes what the system is, where every file lives, and how to use it to produce every book from Book 1 through Book 47. Every person working on this project — writer, illustrator, editor, historian reviewer, or production manager — should read this document first.

---

## What the Series Is Designed to Be

**Educational.** Every factual claim in every book is verified against primary and secondary sources and reviewed by a qualified historian before publication. Simplification is acceptable for the age group. Fabrication is not. The series carries an implicit promise of accuracy to parents, teachers, and librarians, and the production system is built to honor that promise book by book.

**Collectible.** Consistent numbering, cover design, spine format, and trim size make the series gift-ready and shelf-worthy as a complete set. A parent who owns Books 1 through 5 should immediately want Books 6 through 10. The visual and structural identity of the series makes that impulse natural.

**Read-aloud quality.** Every manuscript is written to be spoken aloud by a non-professional reader — a grandparent, a parent at bedtime, a teacher in a classroom circle. Text length, sentence rhythm, word choice, and pacing are calibrated to that context. The books work on the page and in the voice.

**KDP-optimized.** File specifications, metadata, keyword strategy, category selection, and series page configuration are built into the production system from the start. Each book is produced with its Amazon discoverability built in, not retrofitted at upload time.

---

## How the Series Is Designed

### Consistent Format

Every book in the series follows the same structure:

- **Trim size:** 8.5 x 8.5 inches
- **Page count:** 24 pages
- **Interior:** Premium color, KDP color interior specification
- **Structure:** One spread per major narrative beat — opening scene, early life, defining character trait, key historical moment, legacy, closing affirmation directed at the child reader
- **Back matter:** A short "Did You Know?" panel of 2–3 age-appropriate facts, and a series listing of all published titles with their numbers
- **Word count:** Approximately 150–200 words of body text across the full 24 pages

The page count, trim size, and internal structure do not vary between books. Consistency is what makes the series feel like a series rather than a loose collection of individual titles.

### Consistent Voice

All manuscripts are written in the same narrative voice: warm, direct, clear, and celebratory. The voice speaks *to* the child reader, not *at* them. It does not condescend. It does not oversimplify history into falsehood. It handles complexity through selection — choose the right facts for a 4-to-6-year-old, not the wrong facts — and through concrete imagery rather than abstraction.

The full voice standard is documented in `01_Series_Standards/writing-style-guide.md`. Every manuscript must meet that standard before it advances in the production process.

### Consistent Art Style

All illustration prompts are written to produce a unified visual identity: warm color palettes, period-accurate costume and setting detail, expressive but not cartoonish character rendering, natural light sources, and a painterly illustrative style that reads as premium. The art style does not change between books. A child who owns Book 1 should immediately recognize Book 2 as part of the same series on a bookstore shelf or in a sibling's room.

The complete visual identity standard is in `01_Series_Standards/art-direction-bible.md`.

### KDP-Optimized

Every book is built to Amazon KDP's exact specifications for premium color paperback. Correct bleed, margin, spine width (calculated per page count), resolution, and color profile are defined in `02_Templates/kdp-specs.md`. Metadata — title format, subtitle, series name field, keywords, and category selection — follows the template in `02_Templates/metadata-template.md`. The upload checklist is in `02_Templates/kdp-upload-checklist.md`.

---

## The Most Important Files in This System

These four files govern every creative and production decision in the series. Read all four before producing any book. When a decision is not covered elsewhere, these files have the answer.

### 1. `01_Series_Standards/series-bible.md`

The master reference for series-wide consistency. Covers: series identity and positioning, tone contract, page structure, recurring elements (back matter, series listing, cover badge system), what changes book to book, what never changes under any circumstances, and the thematic rules that apply across all 47 volumes. When two people working on this series disagree about a creative choice, the series bible is the authority.

### 2. `01_Series_Standards/writing-style-guide.md`

The complete writing standard for every manuscript. Covers: voice register, sentence length guidelines, vocabulary parameters for ages 4–6, how to handle historical complexity at this age level, pacing structure across 24 pages, read-aloud rhythm, how to write the opening line, how to write the closing line, what belongs in back matter, and annotated craft examples. Also contains the "Craft Standards" section that translates bestseller-informed principles into actionable manuscript rules.

### 3. `01_Series_Standards/historical-accuracy-standard.md`

The accuracy standard every book must meet before publication. Covers: what source types are acceptable for fact verification, how to handle contested historical claims, how to handle myth and legend presented as history, what claims trigger mandatory historian review, how the fact-check log works, and what constitutes a publication hold. This is not a stylistic preference document — it is a minimum standard.

### 4. `01_Series_Standards/art-direction-bible.md`

The complete visual identity specification. Covers: color palette principles per era and per character, character rendering style, period accuracy requirements for clothing and setting, composition rules for 8.5 x 8.5 spreads, natural light direction, cover design system (layout, typography, badge, spine, back cover), and how to evaluate generated images for series-consistency. An illustrator working on Book 20 should be able to open this file and know exactly what the images must look like.

---

## How Books 2–47 Should Be Produced

Every book after Book 1 follows the same repeatable production workflow. The complete workflow — with specific actions, named templates, and defined "done" conditions for each stage — is in `00_Project_Overview/production-workflow.md`. That file is the step-by-step working reference for every title.

The production stages in order are:

1. Research and fact gathering
2. Verified fact sheet creation
3. Historian pre-review (before drafting begins)
4. Manuscript drafting (using `02_Templates/manuscript-template.md`)
5. Bestseller-craft review (using standards in `01_Series_Standards/writing-style-guide.md`)
6. Historian review of manuscript (using `02_Templates/historian-review-template.md`)
7. Revision based on historian feedback
8. Final fact-check log completion (using `02_Templates/fact-check-template.md`)
9. Art planning (using `02_Templates/illustration-plan.md` and `02_Templates/page-by-page-layout.md`)
10. Image prompt generation (using `03_Prompt_Library/prompt-library.md`)
11. Image generation and historical art quality check
12. Layout and KDP file preparation (using `02_Templates/kdp-specs.md`)
13. Metadata preparation (using `02_Templates/metadata-template.md`)
14. KDP upload (using `02_Templates/kdp-upload-checklist.md`)
15. Proof review (physical author proof)
16. Launch and post-launch

Every new book receives its own numbered folder inside `04_Books/` (e.g., `04_Books/02_John_Adams/`) containing all files specific to that title. The folder is populated by working through the production workflow in sequence.

**Do not begin illustration planning before historian review of the manuscript is complete.** Do not upload to KDP before the physical proof has been reviewed page by page.

---

## How Historian Review Fits In

Historian review is mandatory for every book in the series before publication. It is not optional, not skippable for books about "well-known" presidents, and not replaceable by the author's own research, however careful.

The review occurs at two points in the workflow:

**Stage 3 — Historian pre-review:** After the verified fact sheet is assembled but before the manuscript is drafted. The historian confirms or corrects the facts that will form the basis of the manuscript. This step prevents the author from building an entire manuscript around a bad fact, a myth, or an anachronism. The pre-review is lighter than the full manuscript review and is focused on fact accuracy only.

**Stage 6 — Historian review of the manuscript:** After the manuscript is drafted and has passed the internal craft review. The historian reads the full manuscript for factual accuracy, appropriate framing, anachronistic language, and any instance of myth or legend presented as historical fact. Their findings are documented using `02_Templates/historian-review-template.md`. Every flagged item is either corrected or escalated for a judgment call documented in writing.

Publication is on hold until both historian reviews are complete and all flagged items are resolved. This standard is what gives the series its credibility and what allows the "Little Patriots" brand to carry an implied promise of accuracy to the parents, educators, and grandparents who buy these books.

See `01_Series_Standards/historical-accuracy-standard.md` for the complete policy.

---

## How Consistency Is Preserved Across All 47 Books

Consistency across 47 books — potentially produced over multiple years, with different collaborators at different times — is not a function of discipline alone. It is a function of systems. The following components work together to keep every book recognizably part of the same series.

**The series bible** locks in everything that must not vary: structure, page count, voice register, back matter format, thematic approach, cover design system, series numbering conventions, and what the series is and is not. Any deviation from a series-bible rule requires a series-level decision, documented in writing and incorporated into the series bible so it governs all future books.

**The writing style guide** specifies craft at a granular level — sentence length targets, how to handle personal names, how to structure the opening spread, how to write the closing line, how to pace through a 24-page arc. A writer producing Book 35 should be able to use this file to produce a manuscript that is indistinguishable in voice and structure from Book 1.

**The art-direction bible** locks in visual identity: palette approach, rendering style, character expressiveness, period accuracy requirements, composition rules, and the cover design system. An illustrator working on Book 18 should be able to open this file and know exactly what the images must look and feel like.

**Templates** enforce structural consistency at the document level. Every manuscript starts from `02_Templates/manuscript-template.md`. Every fact sheet starts from `02_Templates/fact-check-template.md`. Every historian review uses `02_Templates/historian-review-template.md`. Templates remove ambiguity and ensure each book's production files are organized identically, making it easy to audit any book at any stage.

**The production workflow** ensures process consistency. Same stages, same sequence, same checkpoints, same named deliverables for every title. There is no guessing what has been done and what remains.

---

## How Bestseller-Informed Craft Is Built Into the System

This series does not imitate any other author's work. It does not attempt to reproduce the voice, cadence, or style of any existing picture-book title. Every manuscript is original.

What the series does is build on the *structural and craft principles* that make enduring children's picture books work — principles visible across many different authors and many different decades of successful publishing. These principles are not proprietary. They are the accumulated learning of the form.

The principles extracted and built into this system are:

**Economy of language.** Every word on every page is load-bearing. Nothing is present because it seemed nice or because it filled space. If a word can be cut without loss, it is cut. Picture books at the 150–200 word range live and die by this discipline.

**The hook.** The first spread earns the reader's attention within the first three seconds of reading aloud. It establishes who this person is and why the reader — a 4-year-old sitting in a lap — should care. The hook is not a summary. It is an invitation.

**Concrete imagery over abstraction.** Children ages 4–6 understand what they can see and touch. Abstract concepts — freedom, courage, leadership, justice — are never stated directly. They are rendered through specific, visible actions, objects, and moments. The reader infers the concept from the image.

**Read-aloud rhythm.** Every page is written to be spoken aloud. Sentence length, punctuation choices, and word sound are calibrated to how the text sounds in a parent's voice at 8 p.m. with a child in their lap. This is tested by reading every page aloud during the craft review.

**Warmth.** The subjects of these books are not monuments. They are people. The writing reflects that. It finds the human detail — the cold morning, the worried night, the moment of decision — and gives the child reader a person to recognize, not a statue to admire.

**Pacing.** The 24-page structure moves forward. Each spread advances the story. No spread is a pause, a recap, or a digression. Every turn of the page is a forward step.

**A closing that lands.** The final spread gives the child reader something to carry — a feeling, a quiet sense of connection to the president's story, an implied invitation to their own future. The close is not a summary. It is a landing.

These principles are documented in detail in `01_Series_Standards/writing-style-guide.md` under the "Craft Standards" section. They are applied and evaluated in Stage 5 of the production workflow — the Bestseller-Craft Review — which is a distinct step from the historian accuracy review. Both are required.

---

## Directory Structure

```
the-presidents-for-little-patriots/
├── 00_Project_Overview/
│   ├── README.md                             ← This file — read first
│   ├── series-strategy.md                    ← Commercial and release strategy
│   └── production-workflow.md                ← Step-by-step production for every book
│
├── 01_Series_Standards/
│   ├── series-bible.md                       ← Master consistency reference (READ FIRST)
│   ├── writing-style-guide.md                ← Voice, craft, and manuscript rules
│   ├── historical-accuracy-standard.md       ← Accuracy policy and historian review rules
│   └── art-direction-bible.md                ← Complete visual identity (READ FIRST)
│
├── 02_Templates/
│   ├── manuscript-template.md                ← Start every manuscript here
│   ├── fact-check-template.md                ← Fact-check log for every book
│   ├── historian-review-template.md          ← Used by the historian reviewer
│   ├── illustration-plan.md                  ← Page-by-page art planning
│   ├── page-by-page-layout.md                ← Standard page layout reference
│   ├── metadata-template.md                  ← Amazon KDP metadata per book
│   ├── kdp-specs.md                          ← KDP file specifications and export settings
│   └── kdp-upload-checklist.md               ← Pre-upload and upload verification list
│
├── 03_Prompt_Library/
│   └── prompt-library.md                     ← Image generation prompt system and examples
│
├── 04_Books/
│   ├── 01_George_Washington/
│   │   ├── fact-sheet.md
│   │   ├── historian-pre-review.md
│   │   ├── manuscript.md
│   │   ├── craft-review-notes.md
│   │   ├── historian-review.md
│   │   ├── fact-check-log.md
│   │   ├── illustration-plan.md
│   │   ├── image-prompts.md
│   │   └── metadata.md
│   ├── 02_John_Adams/
│   │   └── [same structure as 01_George_Washington]
│   ├── 03_Thomas_Jefferson/
│   │   └── [same structure]
│   └── [continuing through 47_Donald_Trump]
│
└── 05_Launch_Assets/
    ├── amazon-series-page-copy.md
    ├── a-plus-content-template.md
    └── launch-checklist.md
```

---

## Quick Reference: What to Open and When

| Situation | File to Open |
|---|---|
| Starting any new book | `00_Project_Overview/production-workflow.md` |
| Writing a manuscript | `02_Templates/manuscript-template.md` + `01_Series_Standards/writing-style-guide.md` |
| Logging facts | `02_Templates/fact-check-template.md` |
| Sending to historian | `02_Templates/historian-review-template.md` |
| Planning illustrations | `02_Templates/illustration-plan.md` + `01_Series_Standards/art-direction-bible.md` |
| Writing image prompts | `03_Prompt_Library/prompt-library.md` |
| Preparing KDP files | `02_Templates/kdp-specs.md` |
| Uploading to KDP | `02_Templates/kdp-upload-checklist.md` |
| Writing Amazon metadata | `02_Templates/metadata-template.md` |
| Resolving a series-level question | `01_Series_Standards/series-bible.md` |

---

*This document is a living operator reference. Update it when the file library changes, when templates are added or renamed, or when a series-level production decision changes the workflow. The README should always reflect the current actual state of the system.*

---

**Status: READY**
