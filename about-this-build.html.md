# About this build

This documentation was built on **2026-12-21 17:38 UTC** from commit 41a26c3 on branch main, for **py2mcp 0.1.22** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.22) is behind the latest release on PyPI (0.1.23): `pip install py2mcp` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 41a26c32ccada019bb709678e1165a4f295015e1 |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2mcp         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2mcp                                                                 |
| Run          | 50859716446                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 41a26c32ccada019bb709678e1165a4f295015e1 (in the history of the built commit) |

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
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #6e3f8d                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.23, newer than the documented version (0.1.22).

## Reproduce

```bash
git clone https://github.com/i2mint/py2mcp && cd py2mcp
git checkout 41a26c32ccada019bb709678e1165a4f295015e1
pip install "epythet==0.2.26"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
