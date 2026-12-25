# Experiments and results

[Project overview](../README.md) · [History](history.md) · [Roadmap](roadmap.md)

## Portrait reconstruction

The Nefertiti run used a 250 × 366 reference, a 512 × 768 output, seed 42, four inference steps and guidance 1.0. The notebook reported 5.43 GB of peak GPU allocation during generation. That figure does not cover the entire video workflow. The example files are saved JPEG previews.

| Experiment | Observation | Decision |
|---|---|---|
| RealVisXL, strengths 0.30, 0.45 and 0.60 | The Beethoven painting retained a painted appearance. Stronger edits also changed details of the score and clothing. | Try a reference-based editor. |
| FLUX.2 klein 4B | Nefertiti retained a recognizable headdress and collar. Other tests introduced facial hair on clean-shaven subjects or changed age and clothing. | Keep the model and inspect each still before animation. |
| Depth Anything V2, ControlNet Depth and Realistic Vision 5.1 | On a bearded sculpture, 0.95 followed the shoulder and headdress outlines more closely than 0.55. Both changed the moustache and lost beard curls. | Keep depth guidance experimental. |

## Video tests

Saved outputs from an earlier Beethoven session show 213 restored frames at 30 fps. The animation lasted 7.1 seconds. XTTS generated about 6.03 seconds of speech. The final video had 150 frames at 25 fps and measured 1024 × 1024. The video and speech files decoded successfully. These observations do not measure perceptual quality or lip timing.

KEEP was tested separately on the LivePortrait output. The notebook recorded approximately 210 seconds for that restoration run. MuseTalk consumed the CodeFormer result. No matched speed or quality benchmark established a winner.

## What the Nefertiti preview demonstrates

The [captioned preview](../videos/Nefertiti.mp4) tests Wav2Lip on the reconstructed still with a synthetic voice. It does not validate the full notebook.

During review I found that the animation cell still used the Beethoven sample, even when the reconstruction preview showed Nefertiti. The current notebook uses the generated PNG as the animation source. Its handoff was checked with simulated inputs. A fresh end-to-end run is the first item on the roadmap.
