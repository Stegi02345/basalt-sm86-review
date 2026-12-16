# ildargiv/basalt-3060-12gb - integration notes

Target: [206b1c853604240a7f59a9c31b04bc695aae3c40](https://github.com/ildargiv/basalt-3060-12gb/commit/206b1c853604240a7f59a9c31b04bc695aae3c40) on the default branch main. Snapshot reviewed on 2026-12-16.

Single-GPU Windows / SM86 and constrained VRAM.
Review expert staging, grouped IQ and memory/prefill policy first. Match the actual A3B quantization pair and resident budget; preserve this forks host/device mapping and Windows file-I/O safeguards. The Q4S bridge can be inspected separately, but its CMake and loader dependencies must be reconciled before use.

[Full machine-readable inventory](inventory.json) | [Common technical notes](../../docs/PORTING-NOTES.md) | [Provenance](../../docs/PROVENANCE.md) | [Patch index](../../docs/PATCH-INDEX.md)

## Review status

| File classification | Count |
| --- | ---: |
| identical to local snapshot | 0 |
| identical to original Basalt | 11 |
| identical to Ampere reference | 2 |
| divergent | 138 |
| path absent | 109 |

The 260 selected review files are compared by CRLF-normalized SHA-256. An exact match to the local file is evidence of identical file content, not runtime equivalence. An unchanged original-baseline file is a candidate for inspection, not proof that a feature is missing. A missing path may reflect a refactor.

## Topic-level integration map

| Topic | Same local | Original baseline | Ampere baseline | Divergent | Absent |
| --- | ---: | ---: | ---: | ---: | ---: |
| Build and capability gates | 0 | 0 | 0 | 2 | 0 |
| Expert staging, IQ and routing | 0 | 1 | 1 | 17 | 3 |
| Prefill, GDN, PLE and CUDA | 0 | 2 | 1 | 40 | 11 |
| Attention and KV | 0 | 2 | 0 | 12 | 4 |
| Speculative decoding | 0 | 1 | 0 | 10 | 2 |
| Format compatibility | 0 | 0 | 0 | 0 | 68 |
| Memory and runtime | 0 | 0 | 0 | 14 | 6 |
| Integration | 0 | 0 | 0 | 3 | 2 |
| Test source | 0 | 3 | 0 | 6 | 3 |
| Shared kernels | 0 | 2 | 0 | 34 | 10 |

## Textual patch compatibility

Checks use the exact pinned source archive and original patch bytes. Existing paths required by the patches were extracted into an isolated temporary tree. Git application was checked without applying patches or running target code.

| Patch | Check |
| --- | --- |
| [02-expert-staging.patch](../../patches/ampere-review/02-expert-staging.patch) | Adaptation needed |
| [03-prefill-cuda.patch](../../patches/ampere-review/03-prefill-cuda.patch) | Adaptation needed |
| [04-attention-kv.patch](../../patches/ampere-review/04-attention-kv.patch) | Adaptation needed |
| [05-speculation.patch](../../patches/ampere-review/05-speculation.patch) | Adaptation needed |
| [06-format-compatibility.patch](../../patches/ampere-review/06-format-compatibility.patch) | Pass (text only) |
| [07-memory-runtime.patch](../../patches/ampere-review/07-memory-runtime.patch) | Adaptation needed |
| [08-integration.patch](../../patches/ampere-review/08-integration.patch) | Adaptation needed |
| [09-test-source.patch](../../patches/ampere-review/09-test-source.patch) | Adaptation needed |
| [10-shared-kernels.patch](../../patches/ampere-review/10-shared-kernels.patch) | Adaptation needed |
| [01-build.patch](../../patches/manual-reference/01-build.patch) | Adaptation needed |
| [02-expert-staging.patch](../../patches/manual-reference/02-expert-staging.patch) | Adaptation needed |
| [03-prefill-cuda.patch](../../patches/manual-reference/03-prefill-cuda.patch) | Adaptation needed |
| [04-attention-kv.patch](../../patches/manual-reference/04-attention-kv.patch) | Adaptation needed |
| [05-speculation.patch](../../patches/manual-reference/05-speculation.patch) | Adaptation needed |
| [07-memory-runtime.patch](../../patches/manual-reference/07-memory-runtime.patch) | Adaptation needed |
| [09-test-source.patch](../../patches/manual-reference/09-test-source.patch) | Adaptation needed |
| [10-shared-kernels.patch](../../patches/manual-reference/10-shared-kernels.patch) | Adaptation needed |
| [P2-SM86-FP8-PREFILL.patch](../../patches/focused/P2-FP8-Prefill/P2-SM86-FP8-PREFILL.patch) | Adaptation needed |
| [P3-SM86-FP8-A8.patch](../../patches/focused/P3-FP8-A8-GEMM/P3-SM86-FP8-A8.patch) | Adaptation needed |
| [P4-SM86-NVFP4.patch](../../patches/focused/P4-NVFP4/P4-SM86-NVFP4.patch) | Adaptation needed |
| [ATTENTION-K8V4.patch](../../patches/focused/P5-Decode/Attention-K8V4/ATTENTION-K8V4.patch) | Adaptation needed |
| [HC8-FUSED-ROUTER-256-8.patch](../../patches/focused/P5-Decode/HC8-Fused-Router-256-8/HC8-FUSED-ROUTER-256-8.patch) | Adaptation needed |
| [HC8-PAIR-DOWN.patch](../../patches/focused/P5-Decode/HC8-Paired-Down/HC8-PAIR-DOWN.patch) | Adaptation needed |
| [IQ-GROUPED-A3B.patch](../../patches/focused/P5-Decode/IQ-Grouped-A3B/IQ-GROUPED-A3B.patch) | Adaptation needed |
| [P5-SM86-IQ-STAGING.patch](../../patches/focused/P5-Decode/P5-SM86-IQ-STAGING.patch) | Adaptation needed |
| [PCIE-FUSED-COPY-REBASE.patch](../../patches/focused/P5-Decode/PCIe-Fused-Copy-Rebase/PCIE-FUSED-COPY-REBASE.patch) | Adaptation needed |
| [QSA-QUAD-PROJECTION.patch](../../patches/focused/P5-Decode/QSA-Quad-Projection/QSA-QUAD-PROJECTION.patch) | Adaptation needed |
| [P1-MORE-ASYNC.patch](../../patches/focused/Strata-0179-Comparison/P1-Offload/P1-MORE-ASYNC.patch) | Adaptation needed |
| [P10-HARDWARE-AUTO.patch](../../patches/focused/Strata-0179-Comparison/P10-Hardware-Auto/P10-HARDWARE-AUTO.patch) | Adaptation needed |
| [PR2655.patch](../../patches/focused/Strata-0179-Comparison/P13-PR2655-Swift/PR2655.patch) | Adaptation needed |
| [P2-MONOMOE-SWAPAB.patch](../../patches/focused/Strata-0179-Comparison/P2-MonoMoE/P2-MONOMOE-SWAPAB.patch) | Adaptation needed |
| [P3-ATTENTION.patch](../../patches/focused/Strata-0179-Comparison/P3-Attention/P3-ATTENTION.patch) | Adaptation needed |
| [P4-SPECULATIVE.patch](../../patches/focused/Strata-0179-Comparison/P4-Speculative/P4-SPECULATIVE.patch) | Adaptation needed |
| [P5-PREFILL.patch](../../patches/focused/Strata-0179-Comparison/P5-Prefill/P5-PREFILL.patch) | Adaptation needed |
| [P6-COMPATIBILITY.patch](../../patches/focused/Strata-0179-Comparison/P6-Compatibility/P6-COMPATIBILITY.patch) | Adaptation needed |
| [external-ple.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8-External-PLE/external-ple.patch) | Adaptation needed |
| [P8.1.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.1.patch) | Adaptation needed |
| [runtime.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.2-P8.4-Runtime/runtime.patch) | Adaptation needed |
| [companion.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.3-P8.5-Companion/companion.patch) | Adaptation needed |
| [direct-launch.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.5-Direct-Launch/direct-launch.patch) | Adaptation needed |
| [logical-sections.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.6-Native-Dense/Logical-Sections/logical-sections.patch) | Adaptation needed |
| [native-mtp-dense.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.6-Native-Dense/MTP/native-mtp-dense.patch) | Adaptation needed |
| [loader.patch](../../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.6-Native-Dense/loader.patch) | Adaptation needed |
| [P9-AVX2.patch](../../patches/focused/Strata-0179-Comparison/P9-Q4S-AVX2/P9-AVX2.patch) | Adaptation needed |

A passing format-compatibility patch primarily introduces source files; it does not demonstrate a complete linked loader or build. Build and loader dependencies remain in other groups, including the manual references. A failed check is not a defect report: source evolution, previous implementation, or prerequisites can explain it.

See the full inventory for exact per-file status and hashes. Use [the target check script](../../tools/check_target.py) to repeat the patch checks on a clean checkout of this pinned commit.

## Exact identifier evidence

A literal identifier scan of C/C++/CUDA/Python source (excluding vendored libraries) was performed. These are references to matching identifiers, not a behavioral test. An absent identifier does not establish that the equivalent functionality is absent.

| Area / identifier | Matching source lines | Example location |
| --- | ---: | --- |
| device staging: sm86_device_stage | 0 | - |
| device staging: sm86_gpu_experts | 0 | - |
| device staging: sm86_iq_stage | 0 | - |
| device staging: sm86_dm_tail | 0 | - |
| device staging: BASALT_SM86_PCIE_BLOCK_COPY | 0 | - |
| offload and expert prediction: sm86_more | 0 | - |
| offload and expert prediction: sm86_async_elastic | 0 | - |
| offload and expert prediction: STRATA_Q4_SPECMOEOFF | 0 | - |
| offload and expert prediction: STRATA_Q4_MORE_PREFETCH | 0 | - |
| offload and expert prediction: STRATA_Q4_ASYNC_ELASTIC | 0 | - |
| grouped expert kernels: native_down_sub8_kernel | 5 | [src/kernels/cuda/iq_kernels.cu:2571](https://github.com/ildargiv/basalt-3060-12gb/blob/206b1c853604240a7f59a9c31b04bc695aae3c40/src/kernels/cuda/iq_kernels.cu#L2571) |
| grouped expert kernels: sm86_mmvq_mask | 0 | - |
| grouped expert kernels: sm86_pair | 0 | - |
| attention: sm86_k8v4_tc | 0 | - |
| attention: sm86_qsa_norm_rope | 0 | - |
| attention: qsa_lsa | 0 | - |
| attention: qsa_ward | 0 | - |
| attention: qsa_verify_share | 0 | - |
| attention: STRATA_Q4_DYN_DRAFT_K | 0 | - |
| prefill and FP8: BASALT_SM86_A8_TILED | 0 | - |
| prefill and FP8: BASALT_SM86_HC_PREFILL_TILED | 0 | - |
| prefill and FP8: sm86_gdnf | 0 | - |
| format and speculation: q4s_source | 0 | - |
| format and speculation: q4s_dense_source | 0 | - |
| format and speculation: ple_copy_stream | 0 | - |
| format and speculation: STRATA_Q4_PLE_SPEC_BATCH | 0 | - |

## Integration gates

Preserve existing target behavior and licensing. Inspect the selected topic in context, resolve dependencies, verify build and numerical correctness, then validate the supported model/architecture on hardware. No runtime, parity or performance claim is made for this target.
