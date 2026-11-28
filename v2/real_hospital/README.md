# Realistic low-poly: Hospital (v4)

Clinic and ward pieces: tile floor and wall, hospital bed, IV stand, gurney, exam table, heart monitor, waiting chair, privacy curtain, stethoscope, syringe, pill bottle, clipboard, wheelchair and crash cart. Same faceted crunchy PS1 look. Pair with real_anatomy and real_body_science for medical explainers, and real_characters for patients and staff.

Style: PS1/early-Sims realistic low-poly, matching the other `real_*` packs: faceted geometry, crunchy procedural photo-like textures with Closest (pixel) filtering, matte materials (no gloss).

![preview](preview_real_hospital.png)

**15 assets.** Files: `real_hospital.blend` (one collection per asset, marked as assets), `real_hospital.glb` (all), `glb/<Asset>.glb` (one per asset), `assets.json` (sizes and notes).

| Asset | Category | Size W x D x H (m) | Notes |
|---|---|---|---|
| Hosp_Floor | set | 2.00 x 2.00 x 0.02 | 2 x 2 m hospital tile floor, top at z=0. Tile for a ward or clinic. |
| Hosp_Wall | set | 2.00 x 0.08 x 2.40 | 2 m wide, 2.4 m hospital wall, cream wainscot to 0.85 m, faces -Y. |
| Hospital_Bed | furniture | 2.10 x 0.96 x 0.84 | hospital bed, 2.05 x 0.92 m, mattress top at 0.57 m, pillow at the -X end. Origin at the base. Pose a character lie_back on the mattress. |
| IV_Stand | prop | 0.32 x 0.28 x 1.70 | IV pole, 1.70 m, bag on the +X side, tube hanging down. Origin at the base. Park it beside Hospital_Bed at the pillow end. |
| Gurney | furniture | 1.85 x 0.62 x 0.82 | wheeled gurney, 1.85 x 0.62 m, pad top at 0.82 m. Origin at the base. |
| Exam_Table | furniture | 1.50 x 0.58 x 0.96 | clinic exam table, pad 1.50 x 0.58 m, top at 0.80 m, headrest at +X. Origin at the base. |
| Heart_Monitor | electronics | 0.32 x 0.20 x 0.41 | bedside heart monitor on a short stand, 0.36 m tall, screen faces -Y. Origin at the base. Sit it on a nightstand or the floor. |
| Waiting_Chair | furniture | 0.50 x 0.49 x 0.91 | clinic waiting-room chair, seat at 0.42 m, faces -Y. Origin at the base. |
| Privacy_Curtain | furniture | 1.21 x 0.04 x 2.00 | privacy curtain on a ceiling-height pole, 2.0 m tall, drape 1.16 m along +X. Origin at the pole base. |
| Stethoscope | prop | 0.24 x 0.17 x 0.04 | stethoscope lying flat, 20 cm, chest piece toward -Y. Origin at the base. V.attach to a hand or drape on a neck. |
| Syringe | prop | 0.17 x 0.02 x 0.02 | syringe, 16 cm along X, needle toward -X. Origin at the base. V.attach to hand.R. |
| Pill_Bottle | prop | 0.05 x 0.05 x 0.10 | amber pill bottle, 9 cm, label faces -Y. Origin at the base. |
| Clipboard | prop | 0.22 x 0.32 x 0.02 | clipboard with paper, 22 x 32 cm, clip at +Y. Origin at the base. V.attach to a hand. |
| Wheelchair | furniture | 0.60 x 0.64 x 0.89 | manual wheelchair, seat at 0.46 m, faces -Y, big wheels on X. Origin at the base. Pose a character sit in it and hide or drop the chair legs. |
| Crash_Cart | furniture | 0.55 x 0.40 x 1.00 | red crash cart, 0.55 x 0.40 x 0.94 m. Origin at the base, drawers face -Y. |

## Usage

```python
bed = V.append_asset('real_hospital', 'Hospital_Bed')
V.pose(patient, 'lie_back'); patient.location = bed.location + Vector((-0.2, 0, 0.57))
iv = V.append_asset('real_hospital', 'IV_Stand'); iv.location = bed.location + Vector((-0.9, 0.5, 0))
```

## Conventions

1 Blender unit = 1 m, Z up, fronts face -Y, origins at the base centre (floors have their top surface at z=0). Textures are procedural, made by `_src/tex_v4.py` (numpy/PIL, no downloaded images). Fictional, cartoon/video-game style props for animation; no gore.
