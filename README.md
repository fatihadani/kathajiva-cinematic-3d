# Kathajiva Cinematic Visual Skill
Original reusable Agent Skill for a rounded cinematic 3D cartoon documentary workflow. Indonesian story production, English creative directions, free or authorized tools, Google voice workflow, actual animation and output QA. This repository-ready package does **not** include copied frames, character designs, or soundtrack from the visual reference.

## Use
Install or copy folder `skills/kathajiva-cinematic-3d` into the skills location in a compatible Codex/Agent Skills environment (or import the folder using the application's skill workflow). Then invoke `$kathajiva-cinematic-3d` with your topic, runtime and reference. If installed through a GitHub repository, select the skill folder at that path.

Example: “Gunakan skill kathajiva-cinematic-3d untuk animasi dokumenter 2 menit 48 detik tentang [kisah]. Utamakan karakter 3D membulat original, animasi hidup, objek realistis, pencahayaan sinematik, Google TTS, Rp0, dan MP4 yang sudah diperiksa.”

## Check a shot ledger
`python skills/kathajiva-cinematic-3d/scripts/validate_episode.py skills/kathajiva-cinematic-3d/assets/episode-template.json`

## Optional style test
Free Blender 4.x: `blender -b -t 6 --python skills/kathajiva-cinematic-3d/scripts/blender-style-test.py -- --output ./style-test.png`. It creates an original sample scene, not an imitation or a complete documentary. The Blender source explains editable geometry/lights/camera.

## Reference limits
The linked YouTube Short's metadata and public thumbnail were inspected; playback did not complete. Only the visible design cues are documented as observations. Motion and production software remain unverified. Supply screenshots or a permitted reference clip to refine the skill.

### Example style test
![Original Blender test of a rounded cartoon inventor and wooden mechanism](examples/style-test.png)

The example is a native Blender CPU render from bundled script (540×960, 96 samples in the verified test). It demonstrates a starting point for rounded geometry and modeled environments, not a finished story shot or exact reproduction of the reference. Use more samples/denoising and story-specific rigs for production. Main animation and lip-sync still need episode-specific authoring.
