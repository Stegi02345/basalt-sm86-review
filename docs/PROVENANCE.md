# Source provenance

The collection adapts existing upstream work. It does not assert original authorship for those changes.

| Reference | Revision |
| --- | --- |
| [Basalt](https://github.com/jesdga95/basalt) | fc721dec25adfb0ea7fb1dcbc2bd05c6508599af |
| [Basalt-Ampere](https://github.com/dunkman/Basalt-Ampere) | a9e0d930aff45fe4e0ab9fe926a65cf43d31ea84 |
| [penchopenchov/basalt-ampere](https://github.com/penchopenchov/basalt-ampere) | 0636c6c5feff51c0108e7193002487090ede2d4b |
| [ildargiv/basalt-3060-12gb](https://github.com/ildargiv/basalt-3060-12gb) | 206b1c853604240a7f59a9c31b04bc695aae3c40 |
| [Strata](https://github.com/Niko1221/Strata) original reference | 84b1e8307f5447a2f4a86113b9dedf1556db9506 |
| Strata last reviewed reference | 68d642db54d4e41054f74ff09d9d173dbcaa446d |
| Local source snapshot (not public upstream ancestry) | 125a5dd7a36b304b4821ac288ce7b68195cb4606 plus working-tree edits |

## Documented source references

| Area | Upstream contributor | Reference |
| --- | --- | --- |
| Offload / MoRE / async | Niko1221 | [04bc7e159](https://github.com/Niko1221/Strata/commit/04bc7e159104c5a61bbfe31e45cc27ed13a8eac2) |
| MonoMoE | Niko1221 | [78c384e0a](https://github.com/Niko1221/Strata/commit/78c384e0ae82c6dc44f25c1cf44fcf90c0928d91) |
| K8V4 / QSA sharing | Niko1221 | [0a3511b4f](https://github.com/Niko1221/Strata/commit/0a3511b4f41589ddcbe4066a3a1ad38cc35a3b7d) |
| LSA / graph buckets | Niko1221 | [916715005](https://github.com/Niko1221/Strata/commit/91671500576872842b8e203dbb77ce8aa8ee2db1) |
| Ward | Niko1221 | [067400028](https://github.com/Niko1221/Strata/commit/06740002843c72ea4ebf27c7520b54aafb168a81) |
| Speculative GPU sampling | Niko1221 | [371b2ac15](https://github.com/Niko1221/Strata/commit/371b2ac15f5395db4221245865106a1e04ae04a6) |
| Unified prefill / GDN / HC | Niko1221 | [f02b12965](https://github.com/Niko1221/Strata/commit/f02b12965d83eeaef3eae37da85ac808667b6364) |
| Mixed-format solo staging | penchopenchov | [dfeba1022](https://github.com/penchopenchov/basalt-ampere/commit/dfeba10222934f7c4f91f1688ba0a1cf7162dfb4) |
| Ampere HC FP8 fallback | jRodCt | [PR #3](https://github.com/dunkman/Basalt-Ampere/pull/3) |
| Ampere FP8 and capability fixes | vadimbz | [PR #6](https://github.com/dunkman/Basalt-Ampere/pull/6) |
| Direct PLE anchor overlap | dagnarf | [PR #2655](https://github.com/jesdga95/basalt/pull/2655) |

Additional changes adapt the pinned source references and their existing APIs. The references above identify documented origins, not an exhaustive author-by-author attribution of every line. Preserve source headers and license notices; review original history for individual changes before merging.

## Third-party code

Basalt and Strata MIT notices and the Zstandard BSD notice are included in [licenses](../licenses/). The Q4S integration carries the Strata notice and its bundled decoder retains its source headers. No separate license over upstream code is asserted.
