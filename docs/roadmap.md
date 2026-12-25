# Roadmap

[Project overview](../README.md) · [History](history.md) · [Results](experiments.md)

## First complete demonstration

- [ ] Run the current notebook from a clean GPU session. Record the runtime, package versions, seed and model revisions.
- [ ] Confirm the selected artwork, reconstructed portrait, animation and final video show the same subject. Check lip timing and flicker during speech and silence.
- [ ] Verify image and audio permissions, record source credits and publish one labeled synthetic example.

## Improve resemblance

- [ ] Evaluate frontal and angled sculptures, paintings, head coverings, beards and clean-shaven faces. Record changes in apparent age, face shape, hairline, accessories and clothing.
- [ ] Compare depth alone with depth plus SoftEdge at fixed seeds. Check both silhouette accuracy and whether carved textures reappear.
- [ ] Test frontalization separately on angled inputs. Where possible, compare the result with another photograph of the same sculpture from the front.

## Improve repeatability

- [ ] Compare CodeFormer and KEEP with identical clips, resolution and hardware. Measure runtime, peak memory and visible flicker.
- [ ] Pin dependencies after a successful clean run. Add checkpoints so users can resume after a Colab disconnect.
