# HyperFrames Opening — 45 seconds

This is the editable motion-graphics opening for Episode 001.

## Project files
- `index.html`: master 45-second timeline.
- `hyperframes.json`: canvas and frame-rate settings.
- `compositions/scene-01.html` through `scene-05.html`: five editable scene compositions.
- `OPENING_VOICEOVER_EN.md`: timed narration draft.
- `STORYLINES.md` and `SPEC.md`: selected story direction and quantified art direction.

## Preview and render

Run from this folder with a current HyperFrames CLI:

```bash
npx hyperframes doctor --json
npx hyperframes check . --json --no-craft
npx hyperframes snapshot . --at 0.3,4,10,13,19,22,28,31,37,40,44.5
npx hyperframes preview .
npx hyperframes render . --output renders/episode-001-opening.mp4 --fps 24 --quality high --workers 1
```

## What this opening contains
- Five nine-second motion-graphics scenes.
- Warehouse-inspired vector imagery and a water-filled barrel illustration.
- Verified count: 9,571 barrels.
- Verified market value: more than C$18 million.
- Timeline labels: June 2011, July 2012 and March 31, 2022.
- No licensed stock footage, authentic archival material, narration audio or music yet.

## Important
This is an opening visual draft, not the completed documentary and not authentic archival footage. The warehouse and barrel imagery is illustrative. All legal facts must be checked against the official Supreme Court record before publication.

## Next production stages
1. Run the preview and check.
2. Review the opening visuals.
3. Record or generate and approve narration.
4. Add licensed B-roll, archival material, maps and sound design.
5. Extend the timeline to the complete 12–13 minute documentary.
6. Inspect the entire rendered MP4 before delivery.
