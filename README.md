# TimeCapsule AI
### Reviving Historical Figures Through AI

I built TimeCapsule AI to explore how a painting or sculpture could become a talking portrait. My original final year project animated a still image directly. When I tried paintings, the brushwork moved with the face. That led me to a separate question. Could I first turn the artwork into a believable photographic portrait while keeping its distinctive features?

| Nefertiti · source artwork | FLUX.2 · generated interpretation |
|:---:|:---:|
| <img src="assets/source.jpg" width="250" alt="Angled view of the painted bust of Nefertiti"> | <img src="assets/portrait.jpg" width="250" alt="Front-facing synthetic portrait with a tall blue headdress"> |

The model kept the tall headdress and broad collar while changing the angle. It also added a pendant and changed the clothing. The portrait is an artistic interpretation. It cannot establish what Nefertiti looked like in life.

## Video demo

[Watch Nefertiti speak · MP4, 10 seconds](videos/Nefertiti.mp4) · [Download the MP4](https://raw.githubusercontent.com/Adnan4637/TimeCapsule-AI/main/videos/Nefertiti.mp4)

This captioned preview animates the portrait above with [Wav2Lip](https://github.com/Rudrabha/Wav2Lip) using an [ONNX export](https://huggingface.co/bluefoxcreation/Wav2lip-Onnx), synthetic narration and two animated blinks. It was rendered separately from the LivePortrait and MuseTalk notebook. The words are fictional and the voice is synthetic. The demo is for noncommercial research, academic or personal use.

> You may know my face from the bust of Nefertiti. My voice and movement are imagined by TimeCapsule AI.

**Project status** · The still above comes from a completed reconstruction run. A separate Beethoven run produced a six-second talking video. The revised notebook now passes the reconstructed portrait into animation. That full sequence still needs a fresh GPU test.

## Try it in Google Colab

1. Download the [current notebook](notebooks/TimeCapsule_AI_FLUX.ipynb) and open it in [Google Colab](https://colab.research.google.com/). Select a fresh GPU runtime.
2. Run section 1. In section 2, click **Choose Files** and upload one portrait. You can use the [example image](assets/source.jpg).
3. Run sections 2.1–2.3. Inspect the face, hair and accessories. For a still image, stop here and save the PNG from the output path shown in Colab.
4. For video, run section 2.4 and continue in notebook order. Edit the text and speaker in the speech generation cell. Download the final MP4 from the printed path before disconnecting.

The notebook installs dependencies and downloads model weights. It needs GPU time, disk space for intermediate frames, and access to the public resource folder for the driving clip, CodeFormer and speech files. A free session may end before the video finishes.

## How the current pipeline works

| Stage | Implementation | Purpose |
|---|---|---|
| Portrait | [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | Generate a frontal interpretation of the artwork |
| Motion | [LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | Transfer expressions and head movement from a driving clip |
| Restoration | [CodeFormer](https://github.com/sczhou/CodeFormer) | Restore facial detail in each frame |
| Speech | [XTTS-v2](https://huggingface.co/coqui/XTTS-v2) | Synthesize narration with a preset speaker |
| Lip sync | [MuseTalk 1.5](https://github.com/TMElyralab/MuseTalk) | Match mouth motion to narration |
| Final video | CodeFormer, OpenCV and FFmpeg | Refine the face, smooth changes across frames and combine video with audio |

## Explore the project

- [Project history](docs/history.md) covers the original models, the problems I encountered and why I changed the pipeline.
- [Experiments and results](docs/experiments.md) records what worked, what failed and what remains unverified.
- [Roadmap](docs/roadmap.md) lists the next tests and how I plan to evaluate them.
- [Original notebook](notebooks/archive/TimeCapsule_Original.ipynb) preserves the university prototype for comparison. It depends on the original Drive layout.

## Responsible use

Use authorized images, voices and footage. Label synthetic portraits and speech clearly. Generated narration is fictional unless independently sourced. Model weights are excluded. Check the upstream terms before reuse.

## Project background

Muhammad Adnan · BS Computer Science · Virtual University of Pakistan  
Original final year project supervised by Sonia Salman. The FLUX and LivePortrait workflow is a subsequent independent extension.
