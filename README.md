# SM86 / Qwen4 porting notes

This repository collects source changes for Ampere inference, with a focus on single-GPU Qwen4 workloads and constrained VRAM. It is intended for independent review and selective reuse, not as a replacement release or a ready-to-merge fork.

## Review target

- [Basalt-Ampere a9e0d930aff4](https://github.com/dunkman/Basalt-Ampere/commit/a9e0d930aff45fe4e0ab9fe926a65cf43d31ea84)
- [Original Basalt source baseline fc721dec25ad](https://github.com/jesdga95/basalt/commit/fc721dec25adfb0ea7fb1dcbc2bd05c6508599af)

## Contents

- [Technical notes](docs/PORTING-NOTES.md): implementations, prerequisites, known limitations.
- [Patch index](docs/PATCH-INDEX.md): links, applicable base and review status.
- [Historical validation](docs/VALIDATION.md): recorded passing local correctness tests, scope and limitations.
- [Provenance](docs/PROVENANCE.md): original contributors, source references and licenses.
- [Review procedure](docs/REVIEW.md): how to reproduce the textual checks and what remains open.
- [Manifest](manifest.json): pinned revisions, checksums, file classifications and exclusions.
- [Target compatibility](COMPATIBILITY.md): pinned reviews for other Basalt and Strata projects.

Three categories of material are kept separate:

1. **Focused historical patches**: original implementation steps; not a sequential patch series. They may overlap or require prerequisites.
2. **Ampere review patches**: selected local changes reconciled textually against the pinned Ampere reference, using original Basalt as the common source baseline. Individual and combined patch checks passed. This does not establish buildability or numerical correctness.
3. **Manual reference patches**: overlapping changes expressed against original Basalt. They require manual adaptation; do not apply them directly to Ampere.

The collection intentionally excludes whole-file deletions, unrelated user-interface and community-infrastructure changes, model weights, executables, logs and benchmark results. No comparative performance or quality claim is made. Some optional paths are experimental; see the technical notes before enabling them.

## Historical validation

Recorded local component tests passed for grouped IQ (1,008 bitwise cases), HC8 fused routing (64), HC8 paired down (40), QSA quad projection (8), fused Norm/RoPE (36), K8V4 attention (9 numerical cases), fused PCIe staging (direct and graph), and the standalone native Strata reader (379 samples). See [historical validation](docs/VALIDATION.md) for precise scope and evidence. These passes do not certify another fork or later changes.

## License and reuse

Original authorship and source licenses remain applicable. See [LICENSE](LICENSE), [licenses/](licenses/), and [provenance](docs/PROVENANCE.md). Review upstream history and preserve applicable copyright and license notices when incorporating changes.

Thanks to the Basalt, Basalt-Ampere and Strata contributors for their work.
