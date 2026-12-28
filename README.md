# Kathajiva Cinematic 3D — v2.2

Original reusable Agent Skill for **any** stylized cinematic 3D documentary and social fiction in Indonesian. V2.2 is a universal visual-production protocol, not a preset workshop, vehicle chase, or night-street story. **The previous skill has been upgraded to require a real visual and animation proof, production-quality assets, and user look approval before mass rendering a new style.** A successful MP4 export is not proof of artistic quality.

## Install and invoke

Install/reinstall the folder [skills/kathajiva-cinematic-3d](skills/kathajiva-cinematic-3d) into a compatible Agent Skills environment, replacing the older copy where the application supports it. In Codex, use the skill installer with the repository's skill folder. If the environment uses ZIP upload, use a ZIP containing the skill folder with SKILL.md at its root. An existing locally installed skill does not necessarily update automatically from GitHub.

Invoke `$kathajiva-cinematic-3d` with topic, reference, duration, dialogue/narration split, and production budget. Example:

> Gunakan skill Kathajiva Cinematic 3D v2 untuk fiksi sosial 2 menit 40 detik. Gunakan gambar asli dan gerakan yang mendekati kualitas referensi; buat dulu uji gerak 3–8 detik dengan tokoh dan objek yang benar-benar berinteraksi. Gunakan karakter konsisten, lingkungan detail, dialog natural Indonesia, Google WAV, dan anggaran Rp0. Jangan mulai semua shot sebelum tampilan uji sesuai.

## What changed

- New [reference-quality profile](skills/kathajiva-cinematic-3d/references/reference-quality-profile.md) derived from a privately supplied 15.4-second reference: actual cut clusters, independent character acting, material quality, foreground/midground/background, physical object movement, reaction cuts, tracking, and depth. No reference footage or audio is bundled. Apply these principles to the actual story genre; the reference setting is never mandatory.
- New [visual reference audit](skills/kathajiva-cinematic-3d/scripts/reference_audit.py) for authorized local reference video (visual stream only), [scene production contract](skills/kathajiva-cinematic-3d/assets/scene-production-contract.json), and [contract validator](skills/kathajiva-cinematic-3d/scripts/validate_scene_contract.py) to make project-specific proof, asset licenses, cast continuity, physical actions, environments, and final review mandatory.

- Strict [visual production gate](skills/kathajiva-cinematic-3d/references/v2-production-gate.md) and [production asset workflow](skills/kathajiva-cinematic-3d/references/asset-pipeline.md), with verified license starting points and free-render limits.
- Mandatory real animation proof and original style reference; no toy primitive/simple slideshow substitute, giant subtitle strips, disappearing protagonist, repetitive object-only sequences, or falsely claimed native upscale.
- New [Blender benchmark](skills/kathajiva-cinematic-3d/scripts/cinematic-shot-v2.py): continuous mesh surfaces, separate physical materials, original detailed bike/workshop, fixed-length animated arm chains, hand-to-tool pivot contact, gaze/brows/blink/mouth acting and an actual camera cut. Editable geometry and animation source; native preview.
- [QC script](skills/kathajiva-cinematic-3d/scripts/quality_gate.py), [QC template](skills/kathajiva-cinematic-3d/assets/visual-qc-template.json), expanded asset and storyboard templates. The validator checks evidence and metadata, not subjective quality.

## Verified technical proof (not final episode)
- [Silent moving sample (4s, native 540x960, 24 FPS)](examples/benchmark-v2-motion.mp4)
- [Higher-sample actual Blender frame (720x1280)](examples/benchmark-v2-still.png)
- [Honest evidence review including remaining limitations](examples/benchmark-v2-qc.json)
- [Generated look development target (still illustration only; NOT the rendered motion sample)](examples/lookdev-target-v2.jpg)

![Actual Blender render from new benchmark](examples/benchmark-v2-still.png)

The new motion benchmark has been rendered on Blender 4.3.2 CPU Cycles, 96 actual frames, no upscale, and inspected at multiple points. It proves physical hand/tool contact and shot timing infrastructure, not a full-quality facial/body rig or an exact reference match. A more advanced production rig and higher-sample render remain necessary for premium animation. The lookdev illustration is aspirational, not a claim that the Blender video matches it. The reference poster was originally inspected and browser playback did not complete; in v2.2 a user-supplied reference excerpt was inspected from many visual frames and candidate cuts. The full reference original, exact software/model and soundtrack are still unverified. User aesthetic approval is story-specific and must be checked on actual production proof. No copied original creator footage, soundtrack, user-provided rejected video or private information is included.

## Reproducible commands

```bash
python skills/kathajiva-cinematic-3d/scripts/validate_episode.py skills/kathajiva-cinematic-3d/assets/episode-template.json
python skills/kathajiva-cinematic-3d/scripts/validate_scene_contract.py skills/kathajiva-cinematic-3d/assets/scene-production-contract.json
# For a user-provided local reference (private review, no audio):
python skills/kathajiva-cinematic-3d/scripts/reference_audit.py reference.mp4 --out reference-audit
blender -b -t 8 --python skills/kathajiva-cinematic-3d/scripts/cinematic-shot-v2.py -- --output proof.png --width 720 --samples 96 --frame 44 --engine cycles --blend proof.blend
blender -b -t 8 --python skills/kathajiva-cinematic-3d/scripts/cinematic-shot-v2.py -- --animation --output frames --width 540 --fps 24 --samples 10 --engine cycles
ffmpeg -framerate 24 -start_number 1 -i frames/%04d.png -vf 'hqdn3d=5:4:7:5' -c:v libx264 -pix_fmt yuv420p proof.mp4
python skills/kathajiva-cinematic-3d/scripts/quality_gate.py examples/benchmark-v2-qc.json --video examples/benchmark-v2-motion.mp4
```

Blender builds differ; the local build lacked OpenImageDenoise, so denoising is off by default. Use `--denoise` only when supported. The old `blender-style-test.py` remains for history and compatibility, not as the quality bar. Free licensed asset options must be rechecked per project; no paid services/credits without approval.
