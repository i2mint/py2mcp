# About this build

This documentation was built on **2026-12-24 03:29 UTC** from commit 31c5d46 on branch main, for **py2mcp 0.1.23** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.23) is behind the latest release on PyPI (0.1.24): `pip install py2mcp` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 31c5d469365f137a560e1ce5621ff5b72c2c07ad |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2mcp         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2mcp                                                                 |
| Run          | 51500537057                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 31c5d469365f137a560e1ce5621ff5b72c2c07ad (in the history of the built commit) |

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
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #6e3f8d                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.24, newer than the documented version (0.1.23).

## Reproduce

```bash
git clone https://github.com/i2mint/py2mcp && cd py2mcp
git checkout 31c5d469365f137a560e1ce5621ff5b72c2c07ad
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
