# Repository Agent Instructions

## YouTube documentary project

When working in `youtube-documentary/`, use **OpenMontage** as the production system. Do not use Creative Claw, do not replace the brief with an all-motion-graphics video, and do not restart the project from scratch.

Read these files first:
1. `youtube-documentary/OPENMONTAGE_EXECUTION_BRIEF.md`
2. `youtube-documentary/OPENMONTAGE_LOCAL_PATCH.md`
3. `youtube-documentary/01_RESEARCH_AND_FACT_CHECK.md`
4. `youtube-documentary/02_SCRIPT_EN.md`
5. `youtube-documentary/03_STORYBOARD.md`
6. `youtube-documentary/05_ASSET_AND_RIGHTS_LOG.md`

Use the official upstream repository as a separate checkout:
- https://github.com/OpenMontageInc/OpenMontage
- Pinned reference commit: `816c0f8aa4ab23ca1b0363282592a6441a1efd28`

Do not copy or vendor OpenMontage source into this repository. Its upstream license is AGPL-3.0; preserve the upstream notices and keep the checkout separate.

## Editorial requirements

- This is a narrated, approximately 10-minute, English-language factual documentary.
- Real moving footage must be the visual anchor. Target mix: 70% real video footage, 20% genuine archival stills/documents, 10% restrained motion graphics. These are editorial targets, not rigid quotas.
- Use motion graphics only for a small number of maps, timelines, legal figures, captions and transitions.
- Do not use generated video as a substitute for real footage by default.
- Do not present generic stock footage or generated reconstructions as authentic footage of the 2012 theft.
- Never invent dialogue, private thoughts, exact movements, routes, timestamps, CCTV, police actions or courtroom scenes.
- Keep the C$18m+ market value, C$10m resale income, nearly C$1m stated personal profit and C$9,171,397.57 final fine distinct.
- Keep source URLs, creator/rights holder, licence and usage notes for every asset.
- No paid provider, model or subscription may be used without explicit user approval.
- Do not publish or upload to YouTube without explicit user approval.

## OpenMontage pipeline

Use the built-in `hybrid` pipeline with `broll_footage` as the anchor medium and narration, subtitles, music, maps and legal graphics as support layers. Apply the local manifest patch described in `OPENMONTAGE_LOCAL_PATCH.md` so the asset stage can use OpenMontage's real-footage retrieval tools.

Do not select the built-in `documentary-montage` pipeline for this episode: its own executive-producer guide describes it as a 30–180 second non-narrative montage. It is not the right fit for this 10-minute narrated story.

Follow OpenMontage's `AGENT_GUIDE.md`, the selected pipeline manifest, all stage director skills, preflight, review gates and checkpoint protocol. Do not claim a render exists until the MP4 has been rendered, opened and inspected.
