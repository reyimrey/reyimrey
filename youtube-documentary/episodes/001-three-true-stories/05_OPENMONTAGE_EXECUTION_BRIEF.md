# OpenMontage Execution Brief — Episode 001

## Active concept
**Channel:** Extraordinary True Stories  
**Episode:** 3 True Stories That Sound Completely Made Up  
**Runtime:** 18–24 minutes  
**Language:** Natural American English  
**Audience:** US, Canada, UK, Australia  
**Production system:** OpenMontage, using the existing Codespaces environment.

## Selected pipeline
Use OpenMontage's **hybrid** pipeline, with real B-roll footage as the visual anchor and narration, licensed music, subtitles, archival stills and limited graphics as support. Do not use the short non-narrative documentary-montage pipeline as the main structure.

## Visual treatment
Target mix:
- 30% licensed real moving footage.
- 25% AI-generated illustrative reenactments.
- 20% archival photographs/documents.
- 15% restrained motion graphics.
- 10% titles/transitions.

These are creative targets, not a claim that media has already been acquired. No all-motion-graphics presentation. Clearly label AI reenactments.

## Story chapters
1. 00:00–00:50 — Cold open with all three hooks.
2. 00:50–07:00 — Gregor MacGregor and Poyais.
3. 07:00–12:30 — Cardiff Giant.
4. 12:30–19:30 — Isabella Stewart Gardner Museum.
5. 19:30–20:30 — Closing reflection and channel CTA.
The final duration may vary within 18–24 minutes after narration timing.

## Source-first asset acquisition
Use OpenMontage's `direct_clip_search` for real stock/archive footage first, 2–3 candidate clips per focused query. Inspect thumbnails, avoid duplicates, record rights and map selected clips to scene slots. Use free/public sources only when their actual adapter reports available. Do not invent or imply access to archival footage that is not found.

Search themes:
- 19th-century Central American coastline, sailing ships, archival maps, parchment, historical documents, forest/coastal settlement.
- Cardiff New York countryside, stone carving, museum display, 19th-century newspaper/printing press.
- Boston historic streets, museum galleries, empty gilded frames, archival art photographs, courthouse/exterior.
- General stock may provide visual context, but must not be presented as authentic footage of the events.

## AI reenactments
Use only for scenes impossible to film or where archival footage does not exist. Every such clip must be visually plausible, period-aware and clearly labelled as illustrative. Never invent dialogue or a real person's private thoughts. Do not depict fictional events as genuine archival evidence.

## Narration and music
- Prepare a 30–45 second narration audition first.
- Prefer a free/local voice. If a paid provider is the only acceptable option, present the model and price and wait for approval.
- Select licensed or public-domain music only; no paid generation without approval.
- Keep narration intelligible; target about -14 LUFS integrated and true peak at or below -1.5 dBTP.
- Produce English SRT captions.

## Runtime
Run OpenMontage preflight in the existing Codespace. Compare Remotion and HyperFrames availability. For this footage-led edit, recommend Remotion if available because it can combine real source footage and support layers naturally. Do not switch composition runtime if OpenMontage requires user approval; present the actual options and wait.

## Factual gates
Use `01_RESEARCH_AND_FACT_CHECK.md`. Resolve the open Poyais historical chronology and human-cost sources before final recording. Keep the Cardiff Giant as a deliberate hoax, and Gardner as an unsolved theft. No invented solution or suspect.

## Deliverables
- Final MP4 in `projects/extraordinary-true-stories/001-three-true-stories/renders/final.mp4`
- English narration and final mix.
- English SRT.
- Thumbnail and metadata package.
- Asset manifest and rights register.
- Render/QA report.

Inspect the complete MP4 before delivery. Do not publish to YouTube without explicit approval.
