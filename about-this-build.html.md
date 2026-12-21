# About this build

This documentation was built on **2026-12-21 09:22 UTC** from commit 9678f35 on branch master, for **qh 0.0.31** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.31) is behind the latest release on PyPI (0.0.32): `pip install qh` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 9678f3515c54c20502159fb53aacb0e9cb41ae07 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/qh             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/qh                                                                     |
| Run          | 50768652406                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 9678f3515c54c20502159fb53aacb0e9cb41ae07 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.26  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #3b6600                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.32, newer than the documented version (0.0.31).

## Reproduce

```bash
git clone https://github.com/i2mint/qh && cd qh
git checkout 9678f3515c54c20502159fb53aacb0e9cb41ae07
pip install "epythet==0.2.26"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
