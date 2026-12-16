# Patch index

All entries are source review material. The groups are not guaranteed independently buildable. [Historical validation](VALIDATION.md) records local correctness tests separately from target applicability.

## Current Ampere review patches

| Topic | Files | Textual check |
| --- | ---: | --- |
| [02-expert-staging](../patches/ampere-review/02-expert-staging.patch) | 16 | Pass |
| [03-prefill-cuda](../patches/ampere-review/03-prefill-cuda.patch) | 40 | Pass |
| [04-attention-kv](../patches/ampere-review/04-attention-kv.patch) | 16 | Pass |
| [05-speculation](../patches/ampere-review/05-speculation.patch) | 12 | Pass |
| [06-format-compatibility](../patches/ampere-review/06-format-compatibility.patch) | 68 | Pass |
| [07-memory-runtime](../patches/ampere-review/07-memory-runtime.patch) | 17 | Pass |
| [08-integration](../patches/ampere-review/08-integration.patch) | 5 | Pass |
| [09-test-source](../patches/ampere-review/09-test-source.patch) | 11 | Pass |
| [10-shared-kernels](../patches/ampere-review/10-shared-kernels.patch) | 23 | Pass |

## Manual integration references

Relative to original Basalt, not the Ampere target. Overlapping changes and different file layouts require manual review.

| Topic | Files |
| --- | ---: |
| [01-build](../patches/manual-reference/01-build.patch) | 2 |
| [02-expert-staging](../patches/manual-reference/02-expert-staging.patch) | 6 |
| [03-prefill-cuda](../patches/manual-reference/03-prefill-cuda.patch) | 14 |
| [04-attention-kv](../patches/manual-reference/04-attention-kv.patch) | 2 |
| [05-speculation](../patches/manual-reference/05-speculation.patch) | 1 |
| [07-memory-runtime](../patches/manual-reference/07-memory-runtime.patch) | 3 |
| [09-test-source](../patches/manual-reference/09-test-source.patch) | 1 |
| [10-shared-kernels](../patches/manual-reference/10-shared-kernels.patch) | 23 |

## Focused historical patches

Direct check here means textual application to the pinned Ampere reference; an adaptation status is expected for intermediate steps.

| Patch | Direct check | Historical local validation |
| --- | --- | --- |
| [P2-SM86-FP8-PREFILL.patch](../patches/focused/P2-FP8-Prefill/P2-SM86-FP8-PREFILL.patch) | Adaptation needed | No isolated recorded pass |
| [P3-SM86-FP8-A8.patch](../patches/focused/P3-FP8-A8-GEMM/P3-SM86-FP8-A8.patch) | Adaptation needed | No isolated recorded pass |
| [P4-SM86-NVFP4.patch](../patches/focused/P4-NVFP4/P4-SM86-NVFP4.patch) | Adaptation needed | No isolated recorded pass |
| [ATTENTION-K8V4.patch](../patches/focused/P5-Decode/Attention-K8V4/ATTENTION-K8V4.patch) | Adaptation needed | **PASS (historical) - 36 bitwise Norm/RoPE; 9 K8V4 numerical** ([details](VALIDATION.md#norm-rope-and-k8v4)) |
| [HC8-FUSED-ROUTER-256-8.patch](../patches/focused/P5-Decode/HC8-Fused-Router-256-8/HC8-FUSED-ROUTER-256-8.patch) | Adaptation needed | **PASS (historical) - 64 bitwise cases** ([details](VALIDATION.md#hc8-fused-router)) |
| [HC8-PAIR-DOWN.patch](../patches/focused/P5-Decode/HC8-Paired-Down/HC8-PAIR-DOWN.patch) | Adaptation needed | **PASS (historical) - 40 bitwise cases** ([details](VALIDATION.md#hc8-paired-down)) |
| [IQ-GROUPED-A3B.patch](../patches/focused/P5-Decode/IQ-Grouped-A3B/IQ-GROUPED-A3B.patch) | Adaptation needed | **PASS (historical) - 1,008 bitwise cases** ([details](VALIDATION.md#grouped-iq)) |
| [P5-SM86-IQ-STAGING.patch](../patches/focused/P5-Decode/P5-SM86-IQ-STAGING.patch) | Adaptation needed | **PASS (historical) - fused staging, direct and graph** ([details](VALIDATION.md#pcie-staging-and-copyrebase)) |
| [PCIE-FUSED-COPY-REBASE.patch](../patches/focused/P5-Decode/PCIe-Fused-Copy-Rebase/PCIE-FUSED-COPY-REBASE.patch) | Adaptation needed | **PASS (historical) - direct and graph** ([details](VALIDATION.md#pcie-staging-and-copyrebase)) |
| [QSA-QUAD-PROJECTION.patch](../patches/focused/P5-Decode/QSA-Quad-Projection/QSA-QUAD-PROJECTION.patch) | Adaptation needed | **PASS (historical) - 8 bitwise cases** ([details](VALIDATION.md#qsa-quad-projection)) |
| [P1-MORE-ASYNC.patch](../patches/focused/Strata-0179-Comparison/P1-Offload/P1-MORE-ASYNC.patch) | Adaptation needed | No isolated recorded pass |
| [P10-HARDWARE-AUTO.patch](../patches/focused/Strata-0179-Comparison/P10-Hardware-Auto/P10-HARDWARE-AUTO.patch) | Adaptation needed | No isolated recorded pass |
| [PR2655.patch](../patches/focused/Strata-0179-Comparison/P13-PR2655-Swift/PR2655.patch) | Adaptation needed | No isolated recorded pass |
| [P2-MONOMOE-SWAPAB.patch](../patches/focused/Strata-0179-Comparison/P2-MonoMoE/P2-MONOMOE-SWAPAB.patch) | Adaptation needed | No isolated recorded pass |
| [P3-ATTENTION.patch](../patches/focused/Strata-0179-Comparison/P3-Attention/P3-ATTENTION.patch) | Adaptation needed | No isolated recorded pass |
| [P4-SPECULATIVE.patch](../patches/focused/Strata-0179-Comparison/P4-Speculative/P4-SPECULATIVE.patch) | Pass | No isolated recorded pass |
| [P5-PREFILL.patch](../patches/focused/Strata-0179-Comparison/P5-Prefill/P5-PREFILL.patch) | Adaptation needed | No isolated recorded pass |
| [P6-COMPATIBILITY.patch](../patches/focused/Strata-0179-Comparison/P6-Compatibility/P6-COMPATIBILITY.patch) | Adaptation needed | No isolated recorded pass |
| [external-ple.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8-External-PLE/external-ple.patch) | Adaptation needed | No isolated recorded pass |
| [P8.1.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.1.patch) | Adaptation needed | **PASS (historical) - standalone reader, 379 samples** ([details](VALIDATION.md#native-strata-reader)) |
| [runtime.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.2-P8.4-Runtime/runtime.patch) | Adaptation needed | No isolated recorded pass |
| [companion.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.3-P8.5-Companion/companion.patch) | Adaptation needed | No isolated recorded pass |
| [direct-launch.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.5-Direct-Launch/direct-launch.patch) | Adaptation needed | No isolated recorded pass |
| [logical-sections.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.6-Native-Dense/Logical-Sections/logical-sections.patch) | Adaptation needed | No isolated recorded pass |
| [native-mtp-dense.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.6-Native-Dense/MTP/native-mtp-dense.patch) | Adaptation needed | No isolated recorded pass |
| [loader.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.6-Native-Dense/loader.patch) | Adaptation needed | No isolated recorded pass |
| [P9-AVX2.patch](../patches/focused/Strata-0179-Comparison/P9-Q4S-AVX2/P9-AVX2.patch) | Adaptation needed | No isolated recorded pass |
