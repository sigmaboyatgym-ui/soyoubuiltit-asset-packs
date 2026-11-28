# Realistic low-poly: Anatomy (v4)

Stylized skull (dark sockets, hollow cutaway), brain with visible folds, a glowing amygdala and AMYGDALA label, anatomical heart with aorta and a baked beat, a translucent human-silhouette body with vessels and nerves, and a spinning coin. Same faceted crunchy PS1 look as the other real_* packs. Built for explainer cutaways (danger response, heart rate, tunnel vision, time slowing).

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_anatomy.png)

**6 assets.** Files: `real_anatomy.blend` (one collection per asset, marked as assets), `real_anatomy.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Skull | prop | 0.24 x 0.27 x 0.24 | stylized low-poly human skull, hollow ~22 cm, faces -Y, origin at the base (foramen). Ivory bone texture, dark recessed sockets. Pair with Brain (sits in the cavity). |
| Skull_Cutaway | prop | 0.21 x 0.27 x 0.24 | hollow skull with the right-front quarter of the vault removed so a Brain reads from a 3/4 front-right camera. Origin at the base, faces -Y. Dark eye sockets. |
| Brain | prop | 0.17 x 0.16 x 0.15 | low-poly brain with visible gyri, cerebellum, brainstem, a glowing left amygdala (child mesh Amygdala + empty Amygdala_Target) and a child plane Amygdala_Label. ~16 cm. Origin at the base. Sit it inside Skull, centre near z=0.10 of the skull. |
| Heart | prop | 0.11 x 0.15 x 0.22 | low-poly anatomical heart (~14 cm) with a clear aorta arch, atria, ventricles and a baked lub-dub beat (24-frame cycle at 30 fps, ~75 bpm). Scale the action or change fps to go faster. Origin at the base. Apex points down and slightly to the character's right. Custom prop flow_path is the aorta centreline in root-local metres (for blood-particle shots). |
| Body_Xray | prop | 0.85 x 0.25 x 1.79 | semi-transparent 1.79 m standing human silhouette (victim proportions) with glowing vessels, a chest heart (child Xray_Heart) and yellow spinal nerves. Hands are Xray_Hand.L / Xray_Hand.R (jitter these for a tremor). Faces -Y, origin at the feet. Key emission colour from red to blue to show the stress response calming. |
| Coin | prop | 0.03 x 0.03 x 0.00 | stylized gold coin (not real currency), 28 mm, star emblem, origin at the centre. Spin on local X or Y for a falling-coin shot. |

## Usage

```python
import sys; sys.path.insert(0, "/workspace/assets_v2"); import v2_assets as V
sk = V.append_asset("real_anatomy", "Skull_Cutaway")
br = V.append_asset("real_anatomy", "Brain", location=(0, 0.01, 0.08))
ht = V.append_asset("real_anatomy", "Heart")  # beat is baked on the root; speed up with action scale or fps
The Brain child mesh Amygdala (and empty Amygdala_Target) is the zoom target; Amygdala_Label is the diagram caption.
Body_Xray child Xray_Heart is the chest glow; Xray_Hand.L / Xray_Hand.R can be jittered. Heart["flow_path"] is the aorta centreline in root-local metres.
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
