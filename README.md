# TimeCapsule AI
### Reviving Historical Figures Through AI

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Adnan4637/TimeCapsule-AI/blob/main/notebooks/TimeCapsule_AI_FLUX.ipynb)
[![Code license MIT](https://img.shields.io/badge/code-MIT-25635c)](LICENSE)
[![Status experimental](https://img.shields.io/badge/status-experimental-955219)](docs/experiments.md)

[Watch the 10-second demo](videos/Nefertiti.mp4) · [Run the notebook](#try-it-in-google-colab) · [Review the experiments](docs/experiments.md)

I built TimeCapsule AI to explore how a painting or sculpture could become a talking portrait. My original final year project animated a still image directly. When I tried paintings, the brushwork moved with the face. That led me to a separate question. Could I first turn the artwork into a believable photographic portrait while keeping its distinctive features?

| Original artwork | FLUX.2 reconstruction | Wav2Lip preview |
|:---:|:---:|:---:|
| <img src="assets/source.jpg" width="180" alt="Painted bust of Nefertiti viewed at an angle"> | <img src="assets/portrait.jpg" width="180" alt="Frontal interpretation with a tall blue headdress"> | <a href="videos/Nefertiti.mp4"><img src="assets/demo.gif" width="180" alt="Silent excerpt of the animated portrait. Open the full video with sound."></a> |

The model kept the tall headdress and broad collar while changing the angle. It also added a pendant and changed the clothing. The portrait is an artistic interpretation. It cannot establish what Nefertiti looked like in life.

## Video demo

[Watch Nefertiti speak · MP4, 10 seconds](videos/Nefertiti.mp4) · [Download the MP4](https://raw.githubusercontent.com/Adnan4637/TimeCapsule-AI/main/videos/Nefertiti.mp4)

This captioned preview animates the portrait above with [Wav2Lip](https://github.com/Rudrabha/Wav2Lip) using an [ONNX export](https://huggingface.co/bluefoxcreation/Wav2lip-Onnx), synthetic narration and two animated blinks. It was rendered separately from the LivePortrait and MuseTalk notebook. The words are fictional and the voice is synthetic. The demo is for noncommercial research, academic or personal use.

> You may know my face from the bust of Nefertiti. My voice and movement are imagined by TimeCapsule AI.

**Project status** · The still above comes from a completed reconstruction run. A separate Beethoven run produced a six-second talking video. The revised notebook now passes the reconstructed portrait into animation. That full sequence still needs a fresh GPU test.

## Try it in Google Colab

1. [Open the current notebook in Colab](https://colab.research.google.com/github/Adnan4637/TimeCapsule-AI/blob/main/notebooks/TimeCapsule_AI_FLUX.ipynb) or [download the notebook](notebooks/TimeCapsule_AI_FLUX.ipynb). Select a fresh GPU runtime.
2. Run section 1. In section 2, click **Choose Files** and upload one portrait. You can use the [example image](assets/source.jpg).
3. Run sections 2.1–2.3. Inspect the face, hair and accessories. For a still image, stop here and save the PNG from the output path shown in Colab.
4. For video, run section 2.4 and continue in notebook order. Edit the text and speaker in the speech generation cell. Download the final MP4 from the printed path before disconnecting.

The notebook installs dependencies and downloads model weights. It needs GPU time, disk space for intermediate frames, and access to the public resource folder for the driving clip, CodeFormer and speech files. A free session may end before the video finishes.

## How the current pipeline works

```mermaid
flowchart TD
    A[Painting or sculpture] --> B[FLUX.2 portrait]
    B --> C[LivePortrait animation]
    D[Driving clip] --> C
    C --> E[CodeFormer restoration]
    F[Script and speaker] --> G[XTTS-v2 speech]
    E --> H[MuseTalk lip sync]
    G --> H
    H --> I[Restoration and temporal smoothing]
    I --> J[FFmpeg final MP4]
    G --> J
```

| Stage | Implementation | Purpose |
|---|---|---|
| Portrait | [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | Generate a frontal interpretation of the artwork |
| Motion | [LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | Transfer expressions and head movement from a driving clip |
| Restoration | [CodeFormer](https://github.com/sczhou/CodeFormer) | Restore facial detail in each frame |
| Speech | [XTTS-v2](https://huggingface.co/coqui/XTTS-v2) | Synthesize narration with a preset speaker |
| Lip sync | [MuseTalk 1.5](https://github.com/TMElyralab/MuseTalk) | Match mouth motion to narration |
| Final video | CodeFormer, OpenCV and FFmpeg | Refine the face, smooth changes across frames and combine video with audio |

## What changed since the original project

| Earlier approach | Current choice | Reason for the change |
|---|---|---|
| Direct animation and later RealVisXL trials | FLUX.2 reconstruction | Painted textures survived animation. Stronger RealVisXL edits changed clothing and props. |
| First Order Motion Model at 256 × 256 | LivePortrait | Explore finer expressions and control the crop and driving motion. |
| Wav2Lip-HD | MuseTalk 1.5 | Investigate mouth detail lost during lip sync. |
| Depth guidance trial | Separate experiment | Stronger depth control improved the silhouette in one test but missed the beard curls. |

These are engineering decisions. A matched comparison on the same inputs is still pending.

## Reproducing a run

The [Nefertiti experiment](docs/experiments.md) recorded 5.43 GB of peak GPU allocation during still generation. The full workflow's memory requirement remains unmeasured. CodeFormer uses revision `b33cc7d`. Diffusers, LivePortrait and MuseTalk can change between installations. Record their revisions before comparing runs.

To check both notebook structures, the current notebook's Python syntax and local documentation links without a GPU, run these commands from the repository root.

```bash
python -m pip install nbformat==5.10.4
python validate.py
```

## Explore the project

- [Evaluation guide](docs/evaluation.md) explains how to compare resemblance, motion and lip timing.

- [Project history](docs/history.md) covers the original models, the problems I encountered and why I changed the pipeline.
- [Experiments and results](docs/experiments.md) records what worked, what failed and what remains unverified.
- [Roadmap](docs/roadmap.md) lists the next tests and how I plan to evaluate them.
- [Original notebook](notebooks/archive/TimeCapsule_Original.ipynb) preserves the university prototype for comparison. It depends on the original Drive layout.

## Responsible use

Use authorized images, voices and footage. Label synthetic portraits and speech clearly. Generated narration is fictional unless independently sourced. Model weights are excluded. Check the upstream terms before reuse.

## Project background

Muhammad Adnan · BS Computer Science · Virtual University of Pakistan  
Original final year project supervised by Sonia Salman. The FLUX and LivePortrait workflow is a subsequent independent extension.


## License and citation

The [MIT license](LICENSE) covers the original project code. Review [third-party terms and media credits](THIRD_PARTY_NOTICES.md) before reusing the models or examples. See [CITATION.cff](CITATION.cff) for citation details.
