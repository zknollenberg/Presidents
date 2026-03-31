# Prompt Library
## The Presidents for Little Patriots — Reusable Image Prompt Library

**Author:** Nolan Berg
**Series:** The Presidents for Little Patriots
**Tool:** Midjourney (primary) — see `ai-art-tool-recommendation.md`

---

## How to Use This Library

1. Every prompt in this library is a ready-to-use or nearly-ready-to-use text block.
2. Variable elements are marked in [BRACKETS].
3. Append the **Global Master Style Prompt** to EVERY image you generate for this series — no exceptions.
4. For cross-book consistency: append `--sref [URL_OF_MASTER_STYLE_REFERENCE] --sw 100` to every prompt after Book 1 is approved.
5. Save every approved generation with the prompt used. Log in `image-prompts.md` for each book.

---

## 1. Global Master Style Prompt

*Append this to every single image generated for this series. This is non-negotiable.*

```
warm storybook illustration, semi-realistic painterly style, soft edges on backgrounds, slightly crisper edges on main figures, patriotic color palette (deep navy blue, colonial red, warm cream ivory, aged gold ochre, sky blue), clear single focal point, child-friendly approachable facial expressions, historically accurate period clothing and settings, uncluttered composition, maximum two or three supporting background elements, 8.5 by 8.5 inch square format, print quality 300 DPI, picture book for ages 4 to 6, warm directional natural lighting, golden hour quality light, no neon colors, no cold grays, no modern objects, no electric lighting --ar 1:1 --v 6.1
```

**When to use:** Every single image. Always. This is the series DNA.

---

## 2. Cross-Volume Consistency Prompt

*Use when starting a new book to remind the AI of the established series style. Pair with `--sref`.*

```
continue the established visual series style: same warm semi-realistic storybook illustration aesthetic as previous volumes, same patriotic color palette of navy blue colonial red cream and aged gold, same rendering texture with soft painterly backgrounds and crisper character edges, same figure proportions and child-friendly warmth, same uncluttered composition with dominant central figure, [PRESIDENT NAME] as the central character in period-accurate [ERA] clothing, visually consistent with the style of the series cover illustration --sref [URL] --sw 100 --ar 1:1 --v 6.1
```

**When to use:** Starting every new book (Books 2–47). Replace [URL] with the URL of the approved master style reference image saved from Book 1's approved cover.

---

## 3. Cover Prompt Formula

*Template for generating a book cover illustration. Replace variables.*

```
full cover illustration for a children's picture book, [PRESIDENT NAME] standing in confident warm pose, [SPECIFIC PERIOD CLOTHING DESCRIPTION], [KEY VISUAL ELEMENT — e.g., American flag with 13 stars in background / Mount Vernon in soft background / Continental Army camp in soft background], expression warm and dignified and approachable, clear space at top 15 percent of image for title band text, clear space at bottom 10 percent for author line, patriotic background in [DOMINANT COLOR] fading to warm cream at edges, central figure occupies center 70 percent of image height, no cluttered background elements, warm golden natural light from left, picture book cover art for children ages 4 to 6, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** Generating the front cover illustration for each new book. Customize [PRESIDENT NAME], [SPECIFIC PERIOD CLOTHING DESCRIPTION], and [KEY VISUAL ELEMENT] per book.

**Cover illustration note:** Leave clear, unillustrated bands at top and bottom for typography. The illustration should be designed with the assumption that title text will be placed at top and author name at bottom.

---

## 4. Interior Spread Prompt Formula

*Template for generating interior spread illustrations. Replace variables.*

```
children's picture book interior spread illustration, [SCENE DESCRIPTION — specific, concrete, one clear idea], [PERIOD CLOTHING AND SETTING DETAILS], [EMOTIONAL TONE — e.g., brave and determined / joyful and warm / quiet and dignified], central figure [FIGURE DESCRIPTION] occupies left two thirds of composition, background [BACKGROUND DESCRIPTION — simple, soft, low detail], clear text area in lower third or right third of image, warm natural lighting, no anachronistic objects, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** Every interior spread. Adjust composition guidance based on `illustration-plan.md` for each specific spread.

---

## 5. Scene Correction Prompt

*Use when a generated image is close but needs specific adjustments.*

```
same scene as previous image but with these corrections: [LIST SPECIFIC CORRECTIONS — e.g., remove the object in background right, change the flag to show 13 stars not 50 stars, make the expression warmer and less stern, reduce background detail so the central figure reads more clearly, adjust lighting to warm golden hour instead of cool overhead], keep all other elements the same, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** When an image is 80–90% right but needs targeted fixes. More efficient than regenerating from scratch.

---

## 6. Anachronism Removal Prompt

*Use when a generated image contains a historically incorrect element.*

```
regenerate this scene with these historical corrections: [LIST ANACHRONISMS TO REMOVE AND WHAT TO REPLACE THEM WITH — e.g., replace the modern American flag with a 13-star colonial era flag, remove the eyeglasses, replace the brick building in background with a colonial era wooden structure, remove any visible electric light sources and replace with candle or lantern light], all clothing must be accurate to [YEAR/ERA], no objects that did not exist before [YEAR], [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** Any time historical QC review flags an anachronism in a generated image. Always check against `illustration-plan.md` for each spread.

---

## 7. Historical Clothing Prompt — Late 18th Century American

*Reference-quality prompt segment for period-accurate clothing. Insert into cover or interior prompts.*

**For George Washington as Commander in Chief (1775–1783):**
```
wearing Continental Army commander's uniform: deep blue coat with buff tan facing and lapels, buff waistcoat, white cravat at neck, buff breeches, black boots, gold epaulettes on shoulders, tricorn hat, consistent with American Revolutionary War officer uniform circa 1775 to 1783
```

**For George Washington as President (1789–1797):**
```
wearing formal civilian dress of an American gentleman circa 1789: dark brown or black coat with brass buttons, white waistcoat, white cravat, knee breeches, white stockings, black shoes with buckles, white powdered hair tied back in queue, dignified presidential bearing
```

**For Colonial Era Virginia Civilian (1740s–1760s):**
```
wearing Virginia colonial gentleman's clothing circa 1750: frock coat in muted earth tones, waistcoat, white linen shirt, knee breeches, buckled shoes, white or light gray hair, colonial American frontier or plantation setting
```

**When to use:** Insert the appropriate clothing description block into every cover and interior spread prompt where the president's clothing is depicted.

---

## 8. Clutter Reduction Prompt

*Use when a generated image is too busy or visually complex for ages 4–6.*

```
simplify the composition: remove all secondary background figures and objects except [LIST ELEMENTS TO KEEP — maximum 2 or 3], increase the visual dominance of the central figure to occupy at least 60 percent of the image area, reduce background detail to soft impressionistic shapes and colors only, create clear open space in the lower third for text placement, the child's eye should go immediately to [FOCAL POINT] with no competing visual elements, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** When any image looks too detailed, busy, or complex for a children's picture book spread.

---

## 9. Same-Series-Identity Prompt

*Use when a generated image doesn't look like it belongs to the series.*

```
adjust this illustration to match the established series visual identity: same warm semi-realistic painterly storybook style as the series master reference, same patriotic palette of deep navy colonial red warm cream and aged gold, same soft-edge background texture with crisper figure edges, same warm golden directional lighting, same child-friendly approachable character expression, same uncluttered composition with dominant central figure against simple background, this image must look like it belongs in the same book series as [REFERENCE IMAGE DESCRIPTION], [GLOBAL MASTER STYLE PROMPT] --sref [URL] --sw 80 --ar 1:1 --v 6.1
```

**When to use:** When a generated image is technically accurate but looks stylistically inconsistent with the series.

---

## 10. Patriotic Warmth Without Propaganda Prompt

*Use to calibrate the patriotic feeling — inspiring without being jingoistic or propagandistic.*

```
patriotic but warm, not triumphalist, showing genuine human dignity and quiet pride rather than dramatic nationalism, American flags and symbols used tastefully as background elements rather than as dominant propaganda, the mood is wonder and respect not triumphalism, a child should feel safe and curious looking at this image not stirred to fervor, warm golden palette conveys hope and history not glory and dominance, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** Any scene that risks feeling overly dramatic, propaganda-adjacent, or emotionally manipulative. Especially covers and legacy spreads.

---

## 11. Consistent Title-Area Composition Prompt

*Use when generating cover illustrations to ensure the title band area is always clear.*

```
the top 15 percent of the image must be a solid or near-solid color band suitable for placing white or cream text over, specifically a deep navy blue band at the top of the image, this band should contain no illustration elements and should have high contrast for legibility, the bottom 10 percent of the image should similarly be a clear low-detail area suitable for the author name in small text, the central 75 percent of the image contains the illustration, this layout is consistent across all books in the series and must be maintained exactly, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** Every cover illustration. Non-negotiable. This is what makes all 47 covers look like a series.

---

## 12. Title Page Vignette Prompt

*For the small, elegant vignette on the title page — consistent across all books.*

```
small elegant title page vignette, quill pen resting on aged parchment paper with a small wax seal, soft warm gold and cream tones, simple and dignified, minimal composition, no text visible in the image, the style of an 18th century American document setting, warm candlelight quality, vignette-style soft edges fading to white at edges, suitable for centering on a white title page, [GLOBAL MASTER STYLE PROMPT] --ar 1:1 --v 6.1
```

**When to use:** Title page of every book. This vignette should be nearly identical across all 47 books — a recognizable series element. Generate once for Book 1 and reuse for all subsequent books with only minor variation if desired.

---

Status: READY
