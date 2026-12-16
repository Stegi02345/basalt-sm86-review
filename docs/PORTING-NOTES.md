# Porting notes

Target: Windows x64, CUDA 13.0, SM86, single RTX 3080 Ti (12 GiB VRAM), 32 GiB host RAM, Qwen4-35B-A3B. The active development build targets qwen4exp. These are implementation notes, not benchmark claims. Many paths remain experimental or opt-in.

## 1. SM86 CUDA and architecture
- Additional FP16/INT8 Tensor Core paths, dense projection pairing, fused GDN and mid-chain operations, and capability gates. Keep architecture-specific fallbacks and avoid assuming SM89/SM90 capabilities on Ampere.
- Ampere FP8 prefill fallbacks, tiled A8 GEMM and HC prefill; optional BASALT_SM86_A8_TILED and BASALT_SM86_HC_PREFILL_TILED.
- Additional NVFP4 swizzled path; no claim of native FP4 hardware support.
- See archived P2/P3/P4 and baseline patches, and direct build/shared-kernel diffs.

## 2. Expert routing and staging
- Adapt mixed-format device-planned staging to current DmRouteArgs/DmPlan; 64 max-blob slots, current mapped aliases, separate copy/compute streams and graph fork/join. Opt-in sm86_device_stage, sm86_dm_tail, sm86_gpu_experts, sm86_iq_stage. Current scope is single-card A3B, not a generic mixed-CPU/GPU port.
- Grouped IQ gate/up and down paths for A3B 2048x512 native rows; format and alignment admission gates, no unsupported PDL. GU2 / Down8 opt-ins.
- Fused PCIe copy/rebase uses immutable source aliases and grouped expert IDs, disjoint uint4 copies, and stage_join before grouped compute. Existing alias freshness checks retained.
- MoRE: next-layer prediction, bounded cold-expert staging, validate identity/size/alias before reuse, fall back on miss. Forecast overhead and correctness still need full validation.
- Optional async elastic expert processing and MonoMoE gate/up/down/shared/L2 variants. Preserve deterministic execution and fallback routes.
- Relevant source: decode/expert_dispatch.cpp; decode/verify/{expert_resources,expert_plan,record_moe}.cpp; kernels/dec_moe*; kernels/cuda/iq_kernels.cu.

## 3. Attention / KV
- K8V4 INT8 MMA: m16n8k32 integer QK, FP16 PV, original KV layout; opt-in with separate strict testing mode.
- Fused QSA norm/RoPE for A3B nonsegmented K8V4.
- LSA selection: FP32 warp scoring, threshold/shortlist, radix sort and exact fallback; prefill arithmetic may differ from the BF16 path.
- Verify sharing and Ward selection are approximate; do not describe them as bitwise-equivalent. Ward adds a derived centroid cache and requires rollback/copy/restore handling.
- Bucketed graph capture uses context buckets with recapture on boundary/session change.
- Relevant source: qsa_* kernels, decode/verify/record_qsa.cpp, decode/layer.cpp.
- Full context and numerical parity gates remain open for the current combined candidate.

## 4. Speculative decoding / PLE
- Dynamic Draft-K policy, GPU sampling and DFlash2 vocabulary map; preserve existing verifier/commit behavior and drafter geometry.
- Compact PLE, batched PLE, async copy stream and direct anchor overlap from Basalt PR #2655.
- IQ3_S initially failed strict GPU staging admission; later format admission was amended for IQ1_M/IQ3_S. Keep per-format guards; do not assume all IQ formats benefit from the same settings.
- Broad combinations of experimental flags can regress other quantizations; tune per format rather than enabling everything globally.
- Relevant source: decode/dflash2*, decode/mtp*, spec/draft_policy*, serve/solo.cpp, prefill/ple.cpp.

## 5. Memory and prefill
- Host-aware prefill planning, independent RAM protection, dynamic expert/cache management, scratch aliasing and allocation guards.
- Unified MoE prefill, GDN pair operations, compact PLE prefill and BF16 HC paths, hardware-dependent policy. Keep original loan boundaries and conservative fallbacks.
- Earlier memory tests do not establish full validation for this current working tree.
- New Strata 0.1.81 native dense arena and Basalt 0.8.0 KV reservoir are not claimed as implemented here.
- Relevant source: core/{loader,expert_tier,expert_source,vmm,conversation_store}.cpp, qwen4exp/load and prefill.

## 6. Model compatibility
- Q4S bridge CUDA + AVX2, native Strata reader, external PLE, Compact metadata companions and native dense/MTP streaming preparation.
- Conversion-free startup and all-model equivalence are not established. Existing verified companions are needed for numerical comparison. Runtime integration, native format coverage and AVX2 parity remain open.
- Relevant source: compat/q4s, model_file/loader, qwen4exp/decode/native_dense.cpp.

## 7. Integration and review
- The local source snapshot includes uncommitted changes. This collection is not a validated release. The review collection preserves upstream-only files and separates overlapping edits for manual adaptation.
- Original focused patches may overlap; inspect and adapt against the recipient's current APIs and architecture.
- Test code is included for review; no implication that all tests were executed or passed. Retain fallback paths. Require numerical parity, runtime compatibility, long-context and stability checks for every accepted path.
- Open Ampere PR #15 Q6_K CUTLASS / GDN store fusion and PR #14 dense GDN state fix are not claimed as part of this source. PR #16 GPU prefill routing is complementary, not equivalent to this IQ decode staging work.


## Scope and implementation details

- Existing Basalt distinct-expert grouping already provides multi-hit deduplication. The local offload work adds bounded staging/prediction and optional asynchronous behavior; it is not an independent full implementation of SpecMoEOff++.
- MoRE is restricted to the supported single-GPU A3B verifier geometry and validated alias reuse. The predictor does not replace actual routing. Preserve the fallback.
- Grouped IQ gate/up uses the supported aligned 2048x512 A3B rows; format admission and down-path support differ. Do not generalize the thresholds to other shapes.
- The fused PCIe copy/rebase depends on the stage_join ordering and immutable alias table. Preserve cross-stream synchronization.
- The experimental K8V4 MMA path is not bitwise equivalent by construction. QSA sharing and Ward are approximate. LSA retains exact fallback but may differ from the original BF16 arithmetic.
- Native Strata compatibility currently relies on verified metadata/companion preparation and does not establish support for arbitrary new releases. Full numerical and runtime acceptance is pending.
- The current patch collection is based on a local snapshot, not an upstream merge. It does not contain all new Strata or Basalt releases. The grouped Ampere patches share build/runtime dependencies with manual references; successful textual application does not mean they can be independently built.
