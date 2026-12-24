# About this build

This documentation was built on **2026-12-24 03:32 UTC** from commit 83b3ea5 on branch main, for **py2mcp 0.1.24** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.24) is behind the latest release on PyPI (0.1.25): `pip install py2mcp` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 83b3ea5d94091c69a3ede6dbe494534007364fec |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2mcp         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2mcp                                                                 |
| Run          | 51500979832                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 83b3ea5d94091c69a3ede6dbe494534007364fec (in the history of the built commit) |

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

Latest release: 0.1.25, newer than the documented version (0.1.24).

## Reproduce

```bash
git clone https://github.com/i2mint/py2mcp && cd py2mcp
git checkout 83b3ea5d94091c69a3ede6dbe494534007364fec
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
