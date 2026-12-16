# Review procedure

The collection contains three separate sets of patches. Do not combine historical patches with the current review patches.

## Reproduce the checks

On a clean checkout of the pinned Basalt-Ampere revision, run the included script from this repository:

    python tools/check_patches.py /path/to/clean/Basalt-Ampere

It verifies the reference revision and clean status, checks patch hashes, and runs git apply --check on the current Ampere review patches individually and combined. It does not modify the checkout. The manual and historical patches are not part of that combined check.

## Integration gates

- Review per-topic dependencies and resolve overlapping edits manually; build-system changes are in the manual reference category.
- Preserve all upstream-only files and behavior, architecture guards, fallback paths, memory-reserve limits and stream ordering.
- Verify affected CUDA/CPU kernels, format/shape admission, numerical parity and graph replay.
- Separately validate DFlash2/MTP, cache restoration, long contexts and native model format loading.
- Do not enable approximate or experimental paths globally without explicit validation.
- Check authorship and licensing for any selected changes.

The review collection itself has not been compiled or run. Textual checks are not a functional acceptance test.
