# Target compatibility

Snapshot review dated 2026-12-16. The original Ampere review files and their pinned baseline are unchanged. These additional notes help other maintainers navigate the same collection; they are not new engine releases or tested ports.

See [historical local validation](docs/VALIDATION.md) for recorded passing correctness tests. Historical results are listed separately from target textual compatibility in each applicable target README.

## Overview

| Target | Pinned commit | File paths present | Current groups | Manual references | Focused patches |
| --- | --- | ---: | ---: | ---: | ---: |
| [nixcat-dev/adamant](targets/adamant/README.md) | [518b3173ff2a](https://github.com/nixcat-dev/adamant/commit/518b3173ff2a01a30571b28a598d2e0c1106872a) | 123/260 | 1/9 | 0/8 | 0/27 |
| [Artiik373/amperite](targets/amperite/README.md) | [5430fa9259f7](https://github.com/Artiik373/amperite/commit/5430fa9259f7f10999f80bfd2264b64f9ff1e64a) | 174/260 | 1/9 | 0/8 | 1/27 |
| [ildargiv/basalt-3060-12gb](targets/basalt-3060-12gb/README.md) | [206b1c853604](https://github.com/ildargiv/basalt-3060-12gb/commit/206b1c853604240a7f59a9c31b04bc695aae3c40) | 151/260 | 1/9 | 0/8 | 0/27 |
| [KurrynDev13/Basalt-Ada](targets/basalt-ada/README.md) | [a1d431ff915d](https://github.com/KurrynDev13/Basalt-Ada/commit/a1d431ff915d3413fe972c6add0e813515626db9) | 174/260 | 1/9 | 0/8 | 0/27 |
| [jesdga95/basalt](targets/basalt-upstream/README.md) | [278faa98e5c4](https://github.com/jesdga95/basalt/commit/278faa98e5c4a9ef66a508a7a212bba096222415) | 174/260 | 1/9 | 1/8 | 1/27 |
| [ArminWylin/Basaltere](targets/basaltere/README.md) | [5d98e603b671](https://github.com/ArminWylin/Basaltere/commit/5d98e603b671d834e704d66526ab0db2821ee212) | 150/260 | 1/9 | 0/8 | 0/27 |
| [penchopenchov/basalt-ampere](targets/penchopenchov-ampere/README.md) | [0636c6c5feff](https://github.com/penchopenchov/basalt-ampere/commit/0636c6c5feff51c0108e7193002487090ede2d4b) | 25/260 | 1/9 | 0/8 | 0/27 |
| [alesha-pro/Strata](targets/strata-alesha/README.md) | [ead3842d1a8f](https://github.com/alesha-pro/Strata/commit/ead3842d1a8f8020e54ddaa24da26d77bce071ca) | 0/260 | N/A | N/A | N/A |
| [Niko1221/Strata](targets/strata-upstream/README.md) | [4f07a6b1821d](https://github.com/Niko1221/Strata/commit/4f07a6b1821ddb9f367ed113d68341d7761b1ceb) | 0/260 | N/A | N/A | N/A |

The file counts describe matching paths, not matching implementations. The checks are textual only and the groups are not independent build units. Strata targets have a different source architecture; their notes are source navigation and adaptation guidance, not patch-application results.

## How to use this index

Open the target-specific notes, inspect the exact upstream file references and the linked common patches. The original [Ampere patch index](docs/PATCH-INDEX.md) remains the source of truth for the pinned dunkman reference. No duplicate patch sets are created.
