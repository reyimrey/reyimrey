# OpenMontage Execution Brief — Episode 001

## 1. Official toolchain

Use the official OpenMontage repository:

- Repository: https://github.com/OpenMontageInc/OpenMontage
- Reference commit inspected for this handoff: `816c0f8aa4ab23ca1b0363282592a6441a1efd28`
- License: AGPL-3.0 (see the upstream LICENSE file).

Keep OpenMontage as a separate checkout. Do not copy its source tree into this repository. Preserve its licence and notices.

OpenMontage is an instruction-driven production system for AI coding assistants. The agent must read `AGENT_GUIDE.md`, `PROJECT_CONTEXT.md`, the selected pipeline manifest and the stage director skills, then operate the tool registry and checkpoints. It is not merely a GitHub Action or a standalone video-render API.

## 2. Correct pipeline for this film

Use the built-in **`hybrid`** pipeline, with:

- Anchor medium: `broll_footage`
- Support layers: English narration, subtitles, licensed music, restrained sound design, a small number of maps/timelines/legal-figure cards.
- Delivery: one 16:9 YouTube master, approximately 10 minutes.

The built-in **`documentary-montage`** pipeline is not the right fit. Its own executive-producer guide describes it as a short, 30–180 second, non-narrative thematic montage and says narration is not used unless explicitly requested. This episode is a narrated factual story of approximately 10 minutes.

The hybrid pipeline is source-led and supports narration and support assets. Apply the small local asset-stage patch in `OPENMONTAGE_LOCAL_PATCH.md` to expose the stock-footage retrieval tools for this project.

## 3. Editorial promise

**Working title:** The Great Canadian Maple Syrup Heist  
**Story:** The theft of 9,571 barrels of maple syrup from a Quebec warehouse, the resale chain, discovery in July 2012, and the later Supreme Court case.  
**Target runtime:** 10:00 (acceptable review range 9:30–10:30).  
**Language:** Natural North American English.  
**Frame:** 16:9, 1920×1080, 24 fps.  
**Narration:** Approximately 1,450–1,550 words at 145–155 WPM. The existing script is a longer draft; tighten it to the 10-minute target without dropping legally important distinctions.

### Visual mix

These are editorial targets, not rigid quotas:

- **70% real moving footage:** maple forests, sap collection, syrup production, warehouse/logistics footage, barrels, tractor-trailers, archival/news context, courthouse exteriors.
- **20% genuine archival stills and documents:** official court material, period photographs and properly licensed newspaper/archive imagery.
- **10% restrained motion graphics:** one or two maps, a short timeline, the verified figures, chapter transitions and source citations.

Do not turn the film into a slideshow or a motion-graphics presentation. Do not reuse the previous five-scene HyperFrames opening as the final visual treatment; it was a technical motion-graphics draft and is superseded by this brief.

## 4. Story structure for 10 minutes

Use no more than six chapters:

1. **0:00–0:30 — Hook:** the inventory discovery and the water-filled barrels.
2. **0:30–2:00 — The business:** Quebec maple syrup, the Federation's warehouse and why the inventory mattered.
3. **2:00–4:00 — The operation:** the plan, the barrel substitution and the movement of the syrup.
4. **4:00–6:00 — The resale chain:** Vallières, the resale income and the distinction between market value, revenue and personal profit.
5. **6:00–8:00 — Discovery and trial:** July 2012, investigation, arrests and the 2016 conviction.
6. **8:00–10:00 — The legal outcome:** appeal history, the March 31, 2022 Supreme Court decision, the final fine and conclusion.

Place a re-hook or meaningful visual/audio change every 45–90 seconds. Keep the first major payoff before 2:00. Use chapter markers in the YouTube description.

## 5. Real-footage acquisition

Use OpenMontage's stock-source tools and inspect the actual downloaded thumbnails before choosing clips.

Preferred sources:
- Archive.org, NASA and Wikimedia Commons where relevant and rights-compatible.
- Pexels and Pixabay when their source adapters are available and configured.
- Other providers only when their licence and provenance can be verified.

Use the fast, act-by-act `direct_clip_search` path first: 2–3 candidate clips per query, landscape, minimum 1280 px wide, 3–40 second source clips, skip already-downloaded assets, inspect thumbnails, then manually map the best clip to each scene slot. Reuse a suitable clip from an earlier act rather than downloading duplicates. Fall back to corpus + CLIP ranking only for difficult slots.

Search themes should be specific, for example:
- Quebec maple forest, maple sap collection, sugar shack, maple syrup production.
- Industrial warehouse aisles, food-grade storage barrels, warehouse inventory, loading dock.
- Tractor-trailer on a Quebec highway, freight logistics, shipping containers.
- Maple syrup bottling, bulk syrup containers, agricultural producers.
- Canadian courthouse exterior, Supreme Court of Canada exterior, legal documents, archival newspaper pages.

Generic stock footage is illustrative context, not proof of what happened at the actual warehouse. Label reconstructions where used. Do not fabricate an actual warehouse interior, surveillance footage, police evidence, news footage or a likeness of a named defendant.

## 6. Narration, music and audio

- Use a natural, calm investigative English voice.
- Generate/record a 30–45 second voice sample first and obtain approval before generating the full narration.
- If no suitable free voice is available, present the provider, model and price before any paid call.
- Use a licensed music-library track first. Do not silently switch to paid music generation.
- Mix music approximately 18–20 dB below narration; preserve quiet moments and use restrained ambience/SFX.
- Create and verify word-aligned or sentence-aligned English captions.
- Final mix target: approximately -14 LUFS integrated, true peak at or below -1.5 dBTP.

## 7. Runtime selection

Run OpenMontage preflight first. Check the actual available composition runtimes.

The hybrid pipeline can use Remotion or HyperFrames:
- Remotion is usually the better fit for source footage with React support overlays.
- HyperFrames is viable when the support layer is primarily HTML/GSAP-native.

If both are available, OpenMontage's agent guide requires presenting both with brief-specific pros/cons, recommending one, and waiting for the user's explicit runtime approval. Do not silently lock a runtime.

## 8. Factual and rights gates

Use `01_RESEARCH_AND_FACT_CHECK.md` as the factual source of truth and the Supreme Court of Canada's official record as the primary authority.

Keep these figures separate:
- C$18 million+: estimated market value of all stolen syrup.
- C$10 million: resale income Vallières admitted receiving.
- Nearly C$1 million: his stated personal profit, after certain transport costs.
- C$9,171,397.57: final fine set by the Supreme Court.

Every asset must have an asset ID, source URL, creator/rightsholder, licence/permission, date checked and scene/timecode in `05_ASSET_AND_RIGHTS_LOG.md`.

## 9. Deliverables

- `projects/maple-syrup-heist/renders/final.mp4`
- English narration audio and final mixed audio.
- English SRT captions.
- Thumbnail image and YouTube title/description/chapter package.
- Asset manifest with provenance and rights notes.
- OpenMontage render report and final QA notes.

Inspect the complete MP4 from beginning to end. Validate duration, dimensions, frame rate, codec, audio loudness, clipping, black/frozen frames, subtitle timing and factual accuracy.

Do not publish automatically. Human approval is required before upload.
