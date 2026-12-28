# Quality gate v2 — work small until it looks right

## Why the new gate exists
A file's 1080x1920 metadata can hide a 540p render. A motionless character and a few repeated crops of fruit can fill a timeline but fail storytelling. A successful video export is only the final technical step, not a visual achievement. A rejectable prototype should never be handed off as "finished".

In a rejected prior test, sampled frames showed two nearly identical plastic-like characters, repeated house and leaf geometry; the named lead was absent in many speaking beats; a large dark caption band covered the lower third. Much of the story was depicted as closeups of one type of object without the person doing the action. Fix the root causes: production-ready assets and real performance, scene-specific design, motion tests, meaningful blocking and small caption footprint. This audit fact is included as a generalized lesson, not a copy of the private video.

## Stage A — evidence and concept
- Reference: inspect representative frames across setup, conflict, physical action and payoff, ideally actual motion. Record what is observable and what cannot be verified. Never pretend access to footage or the creator's software.
- Cast: approve a style image with front/three-quarter/profile, neutral/happy/worried expressions, clothing and silhouette. A generated beauty keyframe is **art direction only**, not proof of animation. Match its silhouette and materials in actual rendered output.
- Set: block foreground, midground, background; prop list and scene-specific geography. Model or license detailed story-critical assets. Establish material palette and lighting.

## Stage B — motion proof before committing full film
Render a **story-specific** 3–8 second proof on the actual target pipeline. A single proof or complementary clips must cover character acting, prop/physical interaction and environment/camera/lighting. Use original story-specific actions with setup, contact and response: e.g. mechanic grasps wrench and turns a nut, gardener places seedling in dug soil and pats it, worker lifts load and reacts to weight. Close-up on facial reaction plus wider contact shot. Static crop/zoom is not evidence. Proof should have no permanent subtitle box, no artificial voice, no need for full story.
- Use fixed limb lengths/rig constraints; verify hands attach at contact, feet plant, gaze meets subject/object, posture conveys weight, tool and target really move or change.
- Inspect first, middle/contact, reaction and last frames plus actual playback when supported. A few rendered stills are **not** a motion test.
- Compare the actual story-specific proof with [reference-quality-profile.md](reference-quality-profile.md) and the visual dimensions below, not a subjective single numerical quality score. If the reference is inaccessible, label that comparison incomplete.
- For new style or prior rejection, send compact actual proof + high-res still for user approval. Do not proceed to 25–35 shots from an unapproved look. If user says it is ugly, ask what differs if needed, then change that look, renderer or asset choice and render a new proof. Stop if user cancels.

## Rubric (1 to 5; human visual reviews)
1 = unacceptable; 2 = notable flaw; 3 = technically coherent but below reference; 4 = production-ready for approved art direction; 5 = exceptional.
Record an observed fact and evidence frame/time for each, not just a rating.
| Dimension | Evidence at target |
|---|---|
| Character appeal and consistency | identifiable original silhouette, sculpted continuous head, age-appropriate face/hair/clothes, stable model across angles, natural eye and mouth details |
| Acting and animation | facial expression changes, weight, gaze, anatomical body action, no slide-walk, no mannequin stiffness |
| Props and contact | shape/function/scale match story, fingers hold prop, no disconnected hand or collision, impact/response is visible |
| Environment and staging | distinct purposeful locations and foreground/midground/background, authentic props/surfaces, no repetitive empty set |
| Materials and lighting | controlled specular, believable matte skin/fabric, textured wood/soil/metal, soft rim, contact shadows, cinematic depth; no uniformly shiny toy |
| Camera and composition | medium/wide/close inserts that advance events; framing readable on phone, action and face are not cropped |
| Narrative visual alignment | lead appears in key emotional events, every beat shows the narrated action instead of arbitrary images or repeated generic objects |
| Captions and finish | native target resolution, safe area, no huge dark text bands, no animation replaced by camera-only panning, clean cuts, visual/audio timing verified |

Production approval target: **each score ≥4** based on actual user-approved art direction; numeric gate not a claim of being equal or better than the reference. Reference-quality is never promised when comparison is incomplete. Render/technical evidence and manual review are both required.

## Stage C — shot ledger
Every shot must have a lead/action, proper environment and asset ID, opening/ending pose, camera, light, action and contact notes, narrative beat, actual audio interval, and review status. Reuse coherent models and rooms where story calls for it, not the same closeup every few seconds. Render by shot, preserve continuity and checkpoints. Use native 1080x1920 delivery and 30fps; a clearly labeled low-resolution test is allowed, but never upscaled as "native". Run technical QA on fully decoded output, review actual sampled frames and motion, verify speech/captions. No claims of quality based on metadata alone.
