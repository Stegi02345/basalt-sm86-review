# alesha-pro/Strata - integration notes

Target: [ead3842d1a8f8020e54ddaa24da26d77bce071ca](https://github.com/alesha-pro/Strata/commit/ead3842d1a8f8020e54ddaa24da26d77bce071ca) on the default branch main. Snapshot reviewed on 2026-12-16.

Strata-derived SM86 Qwen4 engine; different engine layout.
Use the source references to review IQ shape admission, staging and stream ordering, K8V4 and DFlash2 policy. Existing native Strata implementations take precedence. No Basalt patch is directly applicable by design; any change must be adapted to this engines source and ABI.

[Full machine-readable inventory](inventory.json) | [Common technical notes](../../docs/PORTING-NOTES.md) | [Provenance](../../docs/PROVENANCE.md) | [Patch index](../../docs/PATCH-INDEX.md)

## Historical local validation

[Recorded passing tests and evidence](../../docs/VALIDATION.md) are from the local SM86 development stages, not this target fork. A historical PASS indicates the stated tested implementation worked within its recorded scope. It does not imply the patch can be applied without adaptation or that this target was tested at runtime.

## Review status

Different engine architecture: none of the 260 selected Basalt review paths occur at the same path. A direct patch check would be misleading and was not performed. The links below are navigation evidence, not a complete feature audit.

## Related upstream source paths

- expert: [engine/include/strata/core/expert_cache.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/expert_cache.hpp), [engine/include/strata/core/expert_cache_refuse.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/expert_cache_refuse.hpp), [engine/include/strata/core/expert_nibble.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/expert_nibble.hpp)
- qsa: [engine/include/strata/kernels/native_qsa.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/kernels/native_qsa.hpp), [engine/include/strata/kernels/native_qsa_indexer.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/kernels/native_qsa_indexer.hpp), [engine/include/strata/kernels/native_qsa_score.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/kernels/native_qsa_score.hpp)
- attention: [engine/include/strata/core/dflash2_attention_mode.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/dflash2_attention_mode.hpp), [engine/include/strata/hy4flash_gguf/attention.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/hy4flash_gguf/attention.hpp), [engine/src/hy4flash_gguf/attention.cu](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/src/hy4flash_gguf/attention.cu)
- draft: [engine/include/strata/core/coupled_draft.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/coupled_draft.hpp), [engine/include/strata/core/draft_cap.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/draft_cap.hpp), [engine/include/strata/core/ink_draft_rule.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/ink_draft_rule.hpp)
- dflash: [engine/include/strata/core/dflash2.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/dflash2.hpp), [engine/include/strata/core/dflash2_attention_mode.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/dflash2_attention_mode.hpp), [engine/include/strata/kernels/dflash2.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/kernels/dflash2.hpp)
- prefill: [engine/include/strata/hy4flash_gguf/prefill_moe.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/hy4flash_gguf/prefill_moe.hpp), [engine/include/strata/prefill/copy_events.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/prefill/copy_events.hpp), [engine/include/strata/prefill/dense_fp4_tc.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/prefill/dense_fp4_tc.hpp)
- ple: [engine/include/strata/core/ple_residency.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/ple_residency.hpp), [engine/include/strata/kernels/native_ple_postops.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/kernels/native_ple_postops.hpp), [engine/include/strata/kernels/ple.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/kernels/ple.hpp)
- native_dense: [engine/include/strata/core/native_dense.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/native_dense.hpp), [engine/src/core/native_dense.cpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/src/core/native_dense.cpp), [engine/src/kernels/native_dense_parity.cpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/src/kernels/native_dense_parity.cpp)
- kv: [engine/include/strata/core/ink_kv_grow.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/ink_kv_grow.hpp), [engine/include/strata/core/ink_kv_reserve.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/ink_kv_reserve.hpp), [engine/include/strata/core/ink_kv_rule.hpp](https://github.com/alesha-pro/Strata/blob/ead3842d1a8f8020e54ddaa24da26d77bce071ca/engine/include/strata/core/ink_kv_rule.hpp)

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
| grouped expert kernels: native_down_sub8_kernel | 0 | - |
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
