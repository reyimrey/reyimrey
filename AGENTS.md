# Repository Agent Instructions

## Active YouTube channel project

The active channel direction is **Extraordinary True Stories**. The current launch episode is:

`youtube-documentary/episodes/001-three-true-stories/`

Read these first:
1. `youtube-documentary/episodes/001-three-true-stories/07_PRODUCTION_STATUS.md`
2. `youtube-documentary/episodes/001-three-true-stories/05_OPENMONTAGE_EXECUTION_BRIEF.md`
3. `youtube-documentary/episodes/001-three-true-stories/01_RESEARCH_AND_FACT_CHECK.md`
4. `youtube-documentary/episodes/001-three-true-stories/02_SCRIPT_EN.md`
5. `youtube-documentary/episodes/001-three-true-stories/03_STORYBOARD.md`
6. `youtube-documentary/episodes/001-three-true-stories/04_ASSET_AND_RIGHTS_LOG.md`

## Required production system

Use **OpenMontage** through the existing GitHub repository and Codespaces environment.

Official upstream:
https://github.com/OpenMontageInc/OpenMontage

Do not use Creative Claw. Do not switch to an unrelated video-generation or editing service. Do not start a new repository or duplicate Codespace. Reuse the existing Codespace if it is running.

The existing project-specific setup is documented in:
- `.devcontainer/devcontainer.json`
- `scripts/setup_openmontage.sh`
- `scripts/prepare_openmontage.py`
- `youtube-documentary/OPENMONTAGE_LOCAL_PATCH.md`

The upstream OpenMontage checkout must remain separate under `.openmontage/`; do not vendor its AGPL-3.0 source into this repository.

## Editorial requirements

- Real story-based documentary, not an all-motion-graphics explainer.
- Target runtime for the launch episode: 18–24 minutes.
- Natural American English narration.
- Editorial visual mix: 30% licensed moving footage, 25% AI-generated illustrative reenactments, 20% archival photographs/documents, 15% restrained motion graphics, 10% titles/transitions.
- These percentages are targets, not evidence of assets already acquired.
- Label AI-generated reenactments clearly; never present them as authentic archival footage.
- No invented dialogue, private thoughts, fake CCTV, fabricated official documents or unsupported claims.
- Preserve Indigenous context in the Poyais story; distinguish the real Mosquitia territory from MacGregor's fictionalized sovereign-state claims.
- Record asset provenance, licence, creator/rightsholder, date checked and scene/timecode.
- No paid provider/model without explicit user approval.
- No YouTube upload or publication without explicit user approval.

## Legacy project

The previous maple-syrup-heist project is paused and retained as legacy material. Do not delete its research or overwrite its facts. It is not the current launch episode.

## Honest reporting

Report only actions that actually happened. Distinguish repository files created from runtime setup, media acquisition, rendering and inspection. Never claim an MP4 exists unless it has been rendered and inspected.
