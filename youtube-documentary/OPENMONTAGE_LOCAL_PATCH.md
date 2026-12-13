# OpenMontage Local Patch — Hybrid Stock-Footage Access

This patch is applied **only inside the separate local OpenMontage checkout** used for this production. Do not push modified upstream OpenMontage files to the upstream repository, and do not vendor the upstream source into this project.

## Why this patch exists

OpenMontage's built-in `hybrid` pipeline is the right narrative shape for a source-led narrated documentary, but its current asset-stage manifest does not list `direct_clip_search`, `corpus_builder` or `clip_search`. These tools exist in the OpenMontage registry and are used by the separate `documentary-montage` pipeline.

The built-in `documentary-montage` pipeline itself is not suitable for this episode because its executive-producer guide defines it as a 30–180 second non-narrative montage. We therefore keep the hybrid narrative stages and expose the existing stock-retrieval tools to its asset stage.

## Patch

In the local OpenMontage checkout, edit `pipeline_defs/hybrid.yaml`. In the `assets` stage:

1. Add these entries to `optional_tools`:
   - `direct_clip_search`
   - `corpus_builder`
   - `clip_search`

2. Add the same three entries to `tools_available`.

3. Increase `orchestration.max_wall_time_minutes` from 12 to 60 for this local long-form production run.

Do not change the other pipeline stages, schemas, tool implementations or upstream files.

## Asset-stage method

Read both:
- `skills/pipelines/hybrid/asset-director.md`
- `skills/pipelines/documentary-montage/asset-director.md`

Use `direct_clip_search` act by act as the first path. It downloads candidate stock clips and thumbnails without the CLIP embedding/corpus overhead. Inspect thumbnails and manually select the best candidate per scene slot. Reuse earlier-act clips where appropriate. Use `corpus_builder` + `clip_search` only for unresolved visual gaps.

## Free-source preflight

Run the OpenMontage tool registry and inspect `direct_clip_search.get_info()` / its source-provider menu.

- Archive.org, NASA and Wikimedia source adapters can work without API keys.
- Pexels requires `PEXELS_API_KEY`.
- Pixabay requires `PIXABAY_API_KEY`.

Use only sources reported as available by the registry. If no relevant free source is available, stop and report the blocker. Do not silently replace real footage with generated clips or motion graphics.

## Local runtime

This is a local, project-specific adjustment. Keep it out of the public upstream repository unless the upstream maintainers explicitly accept it. Record the exact local patch and OpenMontage commit in the production log.
