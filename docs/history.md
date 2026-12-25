# How the pipeline evolved

[Project overview](../README.md) · [Results](experiments.md) · [Next steps](roadmap.md)

## Original university project

I developed the first version between May and November 2025. The goal was to make one still image speak using a short driving video and a written script.

OpenCV detected the face and prepared a 256 × 256 crop. The First Order Motion Model (FOMM) transferred the driver's motion to the portrait. CodeFormer restored detail, XTTS-v2 generated speech, and the Wav2Lip workflow synchronized the mouth. FFmpeg handled audio conversion and video assembly. The [archived notebook](../notebooks/archive/TimeCapsule_Original.ipynb) includes the prototype interface and the original environment assumptions.

## What changed after submission

| Observation in the prototype | Decision | Remaining trade-off |
|---|---|---|
| A fixed face crop could lose hair, beard and clothing. | Pass the complete artwork to FLUX with aspect-aware sizing. | A small face in a wide shot may lack detail. |
| Direct animation retained painted or stone textures. | Add a separate reconstruction step before motion transfer. Use 4-bit loading to reduce GPU memory use. | A plausible face can still differ from the artwork. |
| The 256-pixel input limited detail and expression control. | Replace FOMM with LivePortrait and expose the driving and crop settings. | Outcomes still depend on how well the driving pose fits the source. |
| Lip synchronization softened the mouth area. | Try MuseTalk 1.5 in place of Wav2Lip and compare restoration strengths after synchronization. | Excessive restoration can alter lip shape. |
| Changes in restored detail could flicker across frames. | Use optical flow to align the previous restoration changes with the current frame. Reduce their influence during rapid motion. | Incorrect alignment can cause ghosting. |
| Some packages needed different PyTorch and CUDA versions. | Separate the animation, speech and lip sync environments. | Initial installation takes longer. |

I retained XTTS-v2 because a preset speaker was sufficient to test narration. I also retained CodeFormer for face restoration. The model changes reflect problems observed during development. A controlled comparison across identical inputs is still pending.

The original notebook is a cleaned archive. The updated notebook contains the current implementation. No release tags or historical commits are implied by these labels.
