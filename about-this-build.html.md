# About this build

This documentation was built on **2026-12-29 19:09 UTC** from commit fa11832 on branch master, for **qh 0.0.33** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.33) is behind the latest release on PyPI (0.0.34): `pip install qh` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | fa1183270c0769260c0ce04e2d6ba3e6bc4e2665 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/qh             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/qh                                                                     |
| Run          | 52592962819                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | fa1183270c0769260c0ce04e2d6ba3e6bc4e2665 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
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

Latest release: 0.0.34, newer than the documented version (0.0.33).

## Reproduce

```bash
git clone https://github.com/i2mint/qh && cd qh
git checkout fa1183270c0769260c0ce04e2d6ba3e6bc4e2665
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
