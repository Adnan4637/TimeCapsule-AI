# How to evaluate a talking portrait

[Overview](../README.md) · [Recorded experiments](experiments.md) · [Roadmap](roadmap.md)

Start with one question. Does the same person appear in the uploaded artwork, the reconstructed PNG, the motion clip and the final MP4? Inspect all four before judging visual quality. A convincing video of the wrong subject fails this check.

## Evidence so far

| Input | What was checked | What remains open |
|---|---|---|
| Nefertiti | The tall headdress and collar carried over. A pendant appeared and clothing changed. | Full notebook animation and lip sync |
| Beethoven | A previous session produced a decodable 150-frame video with audio. | Perceptual quality and timing under the revised workflow |
| Bearded sculpture | Depth 0.95 followed the outline better than 0.55 in one comparison. Both lost beard curls. | Repeatability across inputs and seeds |

These observations come from separate tests. The Wav2Lip preview is excluded from notebook performance measurements.

## Repeatable comparison

1. Choose 20 authorized inputs, split evenly between paintings and sculptures. Include frontal and angled faces, straight and curly hair, visible and covered ears, sparse hair, facial hair, clean-shaven faces and head coverings. Record permissions and expected visible attributes before generation.
2. Start each configuration with the same source, framing, seed, driving clip, text and speaker. Change one setting at a time. For reconstruction comparisons, keep the original output from each method, including failed runs.
3. Score each visible attribute as matched or changed. Mark unclear details as unknown and exclude them from the denominator. Compare face proportions, hairline, texture, facial hair, clothing and accessories separately. Score the intended frontal pose separately from resemblance. Monochrome stone gives no reliable ground truth for hair or skin colour.
4. Review playback at normal speed and frame by frame. Check mouth closure on pauses, offset between speech and lip motion, unstable eyes, flicker and dropped frames. Record timestamps. If using SyncNet, report its version and offset convention.
5. Report completed runs over attempted runs, matches over assessable cases per attribute, and representative failures. Record setup and inference time separately.

## Record for each run

| Field | Record |
|---|---|
| Input | Source ID, credit, permission, original dimensions and angle |
| Environment | Git commit, Colab GPU, CUDA, Python, package versions per environment, model revisions |
| Settings | Prompt, seed, inference steps, guidance, driving clip, speaker and script |
| Resources | Setup time, seconds per stage, peak GPU allocation per stage and disk use |
| Output | PNG and MP4 paths, frame count, FPS, duration, resolution and audio presence |
| Review | Same subject at every stage, attribute scores, timestamped issues and failures |
