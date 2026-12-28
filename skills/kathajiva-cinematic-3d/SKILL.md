---
name: kathajiva-cinematic-3d
description: Production-grade original stylized 3D animation for Kathajiva's Indonesian documentary and social fiction stories. Use for professional cinematic art direction, reference breakdown, approved character look development, licensed production assets, acting rigs, story-specific environments, real animation rendering, dialogue sync, and strict visual proof and quality gates. Prioritize native render quality and reject toy-like primitive, slideshow and repetitive shots.
---

# Kathajiva Cinematic 3D — v2.0

## Non-negotiable outcome

The goal is a professional **rounded cinematic 3D short**, not a video that merely exports successfully. Original characters and stories, polished surfaces, credible materials and objects, rich environments, physical acting, intentional camera and lighting. The style of a supplied reference is a benchmark for quality, not permission to copy the creator's exact characters, scene, or music.

Default: Indonesian story/dialogue, English creative and performance directions, 9:16, native 1080×1920, 30 FPS, H.264/AAC MP4. For social fiction use the latest requested runtime (normally 120–170s) and about 50:50 dialogue/narration when suitable. No paid asset, AI generation credit, or subscription without explicit approval.

## Mandatory reference and quality audit

1. Open [reference-analysis.md](references/reference-analysis.md) and [v2-production-gate.md](references/v2-production-gate.md). Inspect multiple **actual visual frames** and motion where playback permits. Separate observed design, motion and inferred technique. Never assert which software/model a creator used without evidence. If the reference is unavailable, ask for the user's clip or a few frames, and continue with provisional art direction where possible.
2. If there is a rejected output, audit that exact output first. Compare lead visibility, on-screen action, background variation, character anatomy, lighting, materials, camera, expression, physical contact, captions, and native source resolution. Do not silently substitute a different film.
3. Select a **production-grade pipeline**. Read [production.md](references/production.md), [art-direction.md](references/art-direction.md), [animation-camera.md](references/animation-camera.md) and [asset-pipeline.md](references/asset-pipeline.md). Use a capable rigged 3D renderer and detailed modeled/licensed assets, or verified free consistent image-to-video generation if available. An image-only tool, toy primitive demonstration, stylized icon, simple 2D image movement, or upscaled draft may never be treated as a full-quality replacement. If no capable free path exists, report the gap rather than disguise it.
4. Create one **style keyframe** (face, action, environment, materials) and a **3–8s native animated proof** including a character performing a real action, a prop with physical contact, and natural reaction/eye motion. Show these BEFORE producing a full episode whenever the style is new, previous work was rejected, or the user requests reference-level quality. Never continue a rejected look by simply changing the script, camera crop or colors. The user decides the subjective style match after seeing an actual moving sample; allow revisions. Prior approved art direction can carry across episodes only when the same character/renderer/quality pipeline is genuinely being used.

## Build and render

- Research real stories with credible sources; for fiction identify it clearly and establish a consistent world. Write Indonesian scenes with drama, conflict, payoff, natural speech, and no logo-first intro. Test at least 5 hook options, select one. Use an actual frame-based story ledger: [episode template](assets/episode-template.json), `python scripts/validate_episode.py episode.json`. Target story-specific 25–35 shots, at least 5 distinct meaningful environments/areas when appropriate (not a fixed count if story needs one place). Every spoken beat needs a matching visual action.
- Lock an original cast in [character-bible-template.json](assets/character-bible-template.json), with approved turnaround, eye/mouth expressions and proportion references. Work from one **master rig** with joint control and fixed scale, clothed mesh, facial controls and consistent material IDs. Use production-ready licensed mesh rigs only with per-asset attribution and explicit identity redesign; no unapproved lookalike. Keep historical costume culturally appropriate.
- Build detailed meshes/PBR environment layers. Treat essential props as hero assets: correct joints, scale, components, roughness and interaction points. Use actual contact targets and object pivots. Animate feet, knees, hands, gaze, brows, breathing and reaction; use IK/FK plus weight shifts, not sliding whole models. One shot has one clear physical/emotional action, each next shot adds new information. Avoid duplicated generic foliage/house loops, giant object-only cutaways, or making a protagonist disappear from their own story.
- Lighting: physically motivated key/fill/rim, realistic contact shadows, direction and contrast, restrained specular, environmental depth, soft bevels and polished material variation. Render face and hero prop at useful size, not distant tiny characters. Use a real 3D perspective camera with intentional shot changes; movement does not replace character animation. No giant subtitle backdrop; use two readable phone-safe lines and simple outline.
- Native final render resolution and frame rate must be recorded and verified. A 360/540/720p proof is allowed for technical iteration, explicitly label as preview. Upscaled output is not native 1080p quality. Confirm rendering budget per shot with actual benchmark; use GPU Eevee when supported, Cycles CPU at reasonable sample budgets only if visual quality holds. Do not assume GPU, denoiser, paid credits, or external video generation.
- Voice: Google AI Studio/Kathajiva Voice Studio when available with exact Indonesian script, distinct character voices and English delivery directions. Use user-supplied WAV/ZIP for actual final timing; map speech to cue boundaries, not arbitrary text length. Preserve pitch and natural pacing. No substitute Dot voice or previously rejected TTS. Keep original or properly licensed music and synced Foley below dialogue; about -14 LUFS-I and ≤ -1 dBTP when feasible.
- Final gate: verify each shot's decoded frames, actual motion (not only metadata), native resolution, acting/contact, identity, environment, audio/word timing, captions, safe area, transition and frame continuity. Compare to approved style. Record evidence in [visual-QC template](assets/visual-qc-template.json) and check with `python scripts/quality_gate.py visual-qc.json --video file.mp4`. A validator assesses evidence completeness, **never certifies subjective cinematic quality or reference equivalence**. If the proof fails or the user dislikes it, rework the look on the smallest critical test, and do not mass-render poor shots. Claim only what has been verified.

## Runnable v2 benchmark (free, original)

The reusable [cinematic-shot-v2.py](scripts/cinematic-shot-v2.py) is a new Blender 4.x reference implementation with continuous rounded meshes, original prop and workshop, procedural PBR materials, an expressive eye/brow/mouth system, fixed-length two-bone arm solving, and a hand following a real wrench pivot every frame. Unlike v1's still-only example, it supports frame-by-frame render and a saved editable .blend project. It is a **diagnostic benchmark**, not a substitute for production-grade acting rigs, story-specific cast, or the requested reference. Use it to check renderer availability, quality and timing.

`blender -b -t 8 --python scripts/cinematic-shot-v2.py -- --output proof.png --width 720 --samples 96 --frame 35 --engine cycles --blend proof.blend`

`blender -b -t 8 --python scripts/cinematic-shot-v2.py -- --animation --output frames --width 540 --fps 24 --samples 12 --engine cycles`

`ffmpeg -framerate 24 -i frames/%04d.png -c:v libx264 -pix_fmt yuv420p proof.mp4`

Use `--denoise` only when the Blender build actually supports OpenImageDenoise. Benchmark the actual environment first; do not claim throughput from metadata. The old `blender-style-test.py` remains for historical compatibility only and **must not be used as the production quality bar**.

## Deliver

Requested complete episodes: verified MP4, editable source/assets/manifest, speech/music/effects separately where available, SRT, hook preview, thumbnail/cover, claims and license ledger, cost, QA report and platform captions. Report progress at substantive milestones. Never claim complete render, exact visual comparison, full playback, listening, licensed asset, or user approval without evidence.
