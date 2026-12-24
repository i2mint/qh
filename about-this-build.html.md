# About this build

This documentation was built on **2026-12-24 03:29 UTC** from commit b1813a6 on branch master, for **qh 0.0.33** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | b1813a657008dd46f952b39a88f9390f90df3edf |
| Branch              | master                                   |
| Tags at this commit | 0.0.33                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/qh             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/qh                                                                     |
| Run          | 51500520821                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 051fb69ca228c59f2c7794877bbbde2ad906fd0f (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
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

Latest release: 0.0.33, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/qh && cd qh
git checkout b1813a657008dd46f952b39a88f9390f90df3edf
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
