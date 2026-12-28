# Kathajiva reference-quality profile — universal, not a scene recipe

Version 2.2. This profile is based on the user-provided visual reference, including a 15.4-second, 1808×1000, 30fps clip supplied for analysis. Review used the video stream only, not the soundtrack. The uploaded clip is landscape/cropped; this does **not** override Kathajiva's usual vertical final format. Do not redistribute the supplied video, frames, distinctive character/vehicle designs, story or soundtrack. No claim is made about the creator's exact software, asset source, or generation model.

Reference: https://www.youtube.com/shorts/YjtYv1K-dXw

## Observed shot structure

Approximate cut candidates, detected with frame differences and visually checked:
| Clip interval | What is visible | Transferable technique |
|---|---|---|
| 0.00–1.33s | Several stylized characters share a cabin shot. They look at different targets; expressions and poses differ. Driver's hands meet the steering wheel; the scene has a clear near frame (windshield) and background. | Stage several actors with independent intentions and gaze targets. Every hand that grips a story-critical object has a contact anchor. Reaction frames clarify conflict. |
| 1.33–6.33s | Exterior tracking reveals multiple moving vehicles, detailed silhouettes, masonry, stairways, buildings/windows, road markings and practical lights. Relative positions change and reflections move across the road. | Show the consequence of a character action in a motivated exterior or wider angle. Use detailed hero props, coherent geography, layered set and real moving camera/object transforms. |
| 6.33–9.17s | Return to interior; faces move from concentration to surprise, another actor turns their head, raises/gestures with a hand, mouths and eyes change. Identical specific hair, clothes and characters persist. | Cut to meaningful reactions, not repeated generic closeups. Use independent eyes, brows, eyelids, jaw, torso and hands; preserve each person's identity across cuts. |
| 9.17–15.40s | A wide tracking/action shot transitions into closer tracking, with camera-relative motion, changing vehicle positions/tilt, visible city background, lights and moving ground reflections. | Movement should change the physical scene, not merely slide a static image. Follow action with camera at an intentional distance; match blur, contact and weight to the action. |

**Four observed shot clusters, about 1.3, 5.0, 2.8 and 6.2 seconds, not a fixed recipe.** The example is an urban action scene; a sad village scene may need soft quiet light and slower acting, while a workshop needs accurate tool/hand contact. Do not require cars, asphalt, night, stunts, particular vehicles, or any particular plot in future stories.

## Quality dimensions to transfer to ANY Kathajiva story

### 1. Character visual identity
- Polished, simplified human anatomy: broad rounded/continuous head, small modeled or integrated nose, eyes embedded plausibly in face with clear white/pupil and visible gaze, not protruding eyeball spheres. Expressive thin/defined brows, variable eyelid and mouth expressions, subtle cheek color (material/vertex color rather than bulging separate balls). Sculpted dark hair with visible coherent masses/strands, no helmet-like slab or identical wigs. Stylize shape while using believable body volume and clothing.
- The observed characters each differ in face, hair, clothing, silhouette and emotion. Design an original cast for each story; use one master model/rig per actor. Keep original face proportions, colors, clothing and recognizable silhouette, including age changes by planned variants.
- **Do not confuse plastic spherical toy limbs with rounded character quality.** A smooth surface alone is not premium character design. Use continuous sculpted/retopologized mesh, rigged body/facial controls, integrated eye sockets, hands with fingers, clearly defined cloth. Use a rigged licensed base only if source, quality, license, and original identity adaptation are verified.

### 2. Character motion and emotional acting
- Independent motion across characters: anticipation, look target, eye/head turn, facial response, weight shift, directional gesture, follow-through. The people listening still react; different poses are not synchronized copies.
- For dialogue: synchronize jaw/lips/visemes and expressions to actual voice; if viseme alignment is unavailable, report amplitude-driven approximation and do not claim full lip sync. Add natural blinks, breathing, small posture shifts and physical intention, not endless idle loop.
- Walking/running: planted foot during stance, heel-toe transfer, knee bend, counter-swing shoulder/hip, correct world travel; no sliding. Test walk from front/side when walking is a major story action.
- Physical action: link tools/hand/prop transforms using IK or rig constraints; model collision and outcome (stone chips, soil displacement, pouring water, vehicle wheel roll, weight/load response) where the story calls for it. Verify action and effect in frames before claiming realism. A camera move does not replace acting.

### 3. Environment and graphics
- Readable, story-specific location with a designed foreground, midground and background. The reference sets use detailed realistic models and textured surfaces alongside simplified stylized humans; this is deliberate. For villages use actual homes, surface wear, irrigation, plants and footpaths; factories use conveyors/industrial detail; markets use storefronts, objects and independent background extras; interior homes include everyday furniture and depth.
- Use production-grade original or licensed model assets with plausible scales, detailed silhouettes, and recognizable functional parts. Complex machinery, vehicles, architecture and foliage must not be approximated as a few cubes/spheres if that undermines the look.
- Use believable PBR materials: fabric matte with seam/weave, skin rough/subtle variation, wood/plaster/soil texture, metal roughness/reflection, glass, paint and water when relevant. Reflections and shadows must respond to actor, environment and practical lights. Use wet specular surfaces only where story/weather warrants. No uniformly shiny plastic render or flat ambient lighting.
- Dress sets in purposeful layers with authentic design, variation and motion: extras, wind in trees or cloth, moving clouds or vehicles, particles, rain, light changes as appropriate. No copy-paste scenery or giant repeated prop covering most of film.

### 4. Cinematography and editing
- Choose camera based on narrative information: establishing for context, medium for acting, close for decision/reaction, inserts for physical causality, tracking/dolly/orbit for real movement. Show character, action and effect in coherent continuity. Cut when perspective adds information; do not force cuts at a fixed time if performance needs longer.
- Purposeful perspective, calibrated lens, stable camera path/easing, motivated depth of field; keep critical faces/objects in focus. Physical parallax and independent actors/background objects prove real spatial movement. Use motion blur only where appropriate and supported, not to hide low detail.
- Light motivated by story (sun/window/fire/lamp/street practical). Use direction, tonal separation, credible bounce/contact shadows, varied illumination; avoid excessive saturation and contrast that make skin/glossy objects unreadable. The reference's night lighting only demonstrates principles, **not the default palette**.
- No overlarge subtitle strip. Mobile captions max two lines, small dark outline, safe margins; never cover action/faces. Full episode uses user's preferred format and actual voice timeline, not the landscape reference's aspect ratio.

## Required comparison in future projects
1. Create original project-specific visual brief using these dimensions. Pick at least three proof moments relevant to that story: **character performance**, **hero prop/contact/action**, and **environment/camera/lighting**; they can appear in one or several 3–8s clips. If a dialogue story, include two characters reacting and a timed speech cue. If the story has no action prop, choose gesture or physical interaction that actually matters.
2. Use the best available approved free or authorized production path. Compare the **actual rendered/animated proof**, not the prompt or pretty AI still, against the quality dimensions. Capture at least an opening, contact/turning-point and reaction frame plus actual video. A generic benchmark is useful for diagnostics, not a story-specific visual approval.
3. Derive a story-specific score/evidence table using [v2-production-gate.md](v2-production-gate.md). Fix any material weakness before full production. The subjective comparison must be judged from the actual result and the user's art direction; never claim equal/exceed without evidence. An unavailable provider or limited hardware is not permission to fall back to inferior primitives and label that "final."
4. After approval, freeze model IDs/materials/rigs, all scene design and continuity; retain production quality through each shot. If new scene introduces fundamentally different environment, weather, age, costume or action, test the hard shot before batching. Carry the same quality standard across stories, not the same plot/prop/location/camera rig by default.
