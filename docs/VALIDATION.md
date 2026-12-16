# Historical validation

Reviewed on 2026-12-16. The following recorded correctness tests were performed during local Windows / RTX 3080 Ti (SM86) development. The archived original focused patch bytes were matched against the published patch checksums (with line-ending normalization where applicable). These results describe the tested historical implementation and scope, not every hunk of a later combined patch or runtime behavior on another fork.

**PASS (historical)** means the stated local test passed. **No isolated recorded pass** means this archive review did not establish an individual test result. Textual target compatibility remains a separate property. No new tests were run for this documentation update.

## Patch-specific recorded passes

### Grouped IQ

- Patch: [IQ-GROUPED-A3B.patch](../patches/focused/P5-Decode/IQ-Grouped-A3B/IQ-GROUPED-A3B.patch).
- Test: `native_grouped_parity --sm86-a3b-iq`.
- **PASS: 1,008/1,008 bitwise cases** across 21 format pairs, including combined graph replays. The later 22nd format pair is not covered.
- Archived record: `06-sm86-a3b-iq.log` and combined component status.

### HC8 fused router

- Patch: [HC8-FUSED-ROUTER-256-8.patch](../patches/focused/P5-Decode/HC8-Fused-Router-256-8/HC8-FUSED-ROUTER-256-8.patch).
- **PASS: 64/64 bitwise routing comparisons** after test reset synchronization correction.
- Archived record: fused-router `parity.log`.

### HC8 paired down

- Patch: [HC8-PAIR-DOWN.patch](../patches/focused/P5-Decode/HC8-Paired-Down/HC8-PAIR-DOWN.patch).
- **PASS: 40 bitwise paired/unpaired comparisons** across ten token widths and four apply/inject combinations.
- Archived record: paired-down `parity.log`.

### QSA quad projection

- Patch: [QSA-QUAD-PROJECTION.patch](../patches/focused/P5-Decode/QSA-Quad-Projection/QSA-QUAD-PROJECTION.patch).
- Test: `bf16_gemv_parity --qsa-quad`.
- **PASS: 8/8 bitwise comparisons**, four BF16 matrices, T=1..8.
- Archived record: `01-qsa-quad.log` and combined component status.

### Norm/RoPE and K8V4

- Patch: [ATTENTION-K8V4.patch](../patches/focused/P5-Decode/Attention-K8V4/ATTENTION-K8V4.patch).
- Tests: `rope_parity --norm-rope`, `qsa_prompt_attn_parity --k8v4-a3b`.
- **PASS: 36/36 bitwise Norm/RoPE comparisons; 9/9 numerical K8V4 cases**, context lengths 512/8192/32768 and query widths 1/4/8.
- K8V4 numerical pass is not bitwise parity and does not cover the later INT8-MMA variant.
- Archived records: `02-norm-rope.log`, `03-k8v4-a3b.log` and combined component status.

### PCIe staging and copy/rebase

- Patches: [P5-SM86-IQ-STAGING.patch](../patches/focused/P5-Decode/P5-SM86-IQ-STAGING.patch), [PCIE-FUSED-COPY-REBASE.patch](../patches/focused/P5-Decode/PCIe-Fused-Copy-Rebase/PCIE-FUSED-COPY-REBASE.patch).
- Tests: `dec_moe_parity --stage-sm86-fused-direct`, `dec_moe_parity --stage-sm86-fused`.
- **PASS: direct execution and CUDA graph replay, zero reported errors** in the corrected fixture. The fixture expects CPU fallback for duplicate IDs and allocates the full staging guard.
- This is a combined staging/copy/rebase test, not independent validation of every staging variant.
- Archived records: `04-stage-sm86-fused-direct.log`, `05-stage-sm86-fused.log` and combined component status.

The six combined component runs for grouped IQ, quad projection, Norm/RoPE, K8V4 and fused staging all recorded exit code 0. Recorded historical engine SHA-256: `6080a4c04d379408e2405cecca628989d1efd71b6cf74775d5825858e12371dd`. This is a historical build identifier, not a reproducible build of the current review patches.

### Native Strata reader

- Patch: [P8.1.patch](../patches/focused/Strata-0179-Comparison/P8-Native-Strata/P8.1.patch).
- Test: `q4s_direct_source_test`.
- **PASS: 123 trunk and 256 MTP samples** (379 total). Standalone expert-source reader only, not native dense conversion or full runtime.
- Archived record: `reader-test.log`, marker `NATIVE_STRATA_DIRECT_SOURCE_PASS`.

## Earlier related correctness results

These are historical package-level results, not isolated passes of later focused patches.

| Area | Recorded result | Scope |
| --- | --- | --- |
| CUDA package | PASS: 12/12 runs | Eight component runs (dense, I8, HC8, HC FP8, mid-chain, K-quant, NVFP4, MXFP8) and four model runs. Not proof of later FP8/NVFP4 prefill patches. |
| Drafter package | PASS: 15/15 cases | Eight component, five model and two synthetic DMTP cases. Does not isolate later dynamic Draft-K, GPU sampling or direct PLE overlap. |
| MTP and DFlash2 cache restore | PASS: 2/2 runs | Stable-GPU restore token parity. Earlier long-context speculative parity failures limit generalization. |
| Memory package | PASS: 10/10 component runs and recorded runtime gates | 131063 prompt tokens plus one generated token, overflow refusal, recall and twice restoring 114688 cached tokens. Host-aware prefill port was incomplete. |
| Earlier combined candidate CPU checks | PASS: 3/3 tests | Admission floor, prefill plan and loan moves. Not the later complete prefill package. |
| Combined P1-P6 IQ2_S smoke | PASS: 2/2 cases | Short generation checks, not individual numerical parity. |
| Native MTP smoke | PASS: 2/2 cases | Earlier native-reader integration; not later native-dense/MTP conversion parity. |

Historical engine SHA-256 identifiers recorded by the acceptance reports:

- CUDA package: `b4b0a2ba97b043bbe054565f5d8c0604bbaccd611e217fa44e8380a04e05e811`
- Drafter package: `5a39e2716c4924455e7daaf6c536e649e171803b995993783937181240806624`
- Stable restore / memory package: `06237fed5b54d4cd07fa10a3fc581dd88c15ae65c82720b4df61a68e9c696b0c`

## Limits and open items

Earlier cache-restore token divergence, strict speculative-width failures and native Compact launch failures were recorded. Later stable MTP/DFlash2 restore and long-context memory tests passed within their stated scope. Initial strict IQ3_S staging failed; the later format admission change is not covered by the 21-pair IQ test. Isolated recorded passes for the newer MoRE/Async Elastic, MonoMoE, INT8-MMA/LSA/Ward, speculative policies, native Compact dense conversion, Q4S AVX2 and hardware auto policy have not been established by this review.

Raw logs, machine-specific paths, prompts, model output and timing/benchmark data remain unpublished. The records above are curated observations, not independently reproduced results. No target-fork runtime validation is claimed. See [target compatibility](../COMPATIBILITY.md) and [patch index](PATCH-INDEX.md).
