# uv Migration Report

## Summary

- Branch: `chore/migrate-to-uv`.
- Python pin: `3.14` (`.python-version`); `requires-python = ">=3.14,<3.15"`.
- The project is configured as a non-package uv project. Runtime and notebook tooling dependencies are declared in `pyproject.toml` and resolved in `uv.lock`.
- No notebook source, output, or kernelspec metadata was modified.

## Discovery and version choice

| Item | Finding |
| --- | --- |
| Dependency/configuration files before migration | `pyproject.toml` and `README.md`; no `requirements*.txt`, constraints, `setup.py`, `setup.cfg`, `Pipfile`, `environment.yml`, `runtime.txt`, `tox.ini`, `Dockerfile`, `Makefile`, or GitHub Actions workflow. |
| Dependency source | The existing `pyproject.toml` was the only dependency manifest. |
| Notebooks | Six notebooks. Three identify their kernelspec display as `.venv (3.14.8)`; all kernelspec names are `python3`, and the others use generic Python 3 labels. |
| Python evidence | Existing project metadata required `>=3.14`; the current environment was Python 3.14.8. The `3.14` pin matches both this requirement and notebook metadata. |
| uv | `uv 0.12.23 (46b84fd0b 2026-10-03 x86_64-pc-windows-msvc)`. |
| pip references | The sole remaining project `pip install` reference is the first code cell of `api_integration_adv_handling_of_responses.ipynb`; README setup instructions now use uv. No CI or Docker instructions were present. |

The system `python --version` command was unavailable at discovery; the existing project environment reported Python 3.14.8. Other notebook metadata was either generic or identified the 3.14.8 environment.

## Final `pyproject.toml`

```toml
[project]
name = "classroom-notebooks"
version = "0.1.0"
description = "Classroom notebooks for Google Generative AI and LangChain examples"
readme = "README.md"
requires-python = ">=3.14,<3.15"
dependencies = [
    "google-genai>=3.7.0",
    "langchain>=1.5.0",
    "langchain-core>=1.9.1",
    "langchain-google-genai>=4.5.4",
    "pydantic[email]>=2.14.3",
    "python-dotenv>=1.2.4",
    "requests>=2.34.2",
]

[tool.uv]
package = false
constraint-dependencies = ["soupsieve<4"]

[dependency-groups]
dev = [
    "ipykernel>=7.4.0",
    "ipython>=9.18.0",
    "jupyterlab>=4.6.5",
    "nbconvert>=7.17.2",
]
```

`ipykernel`, `ipython`, `jupyterlab`, and `nbconvert` are notebook tooling in the `dev` group. `soupsieve<4` retains the baseline major version after the initial resolver comparison selected version 4.

## Dependency comparison

The captured environment changed from 174 packages to 124 packages. There were three new package names, 53 baseline-only names, and 19 version changes.

| Change | Packages | Reason |
| --- | --- | --- |
| Runtime direct dependencies before | `dotenv`, `jupyterlab`, `langchain`, `langchain-google-genai`, `llama-index`, `matplotlib`, `pandas`, `requests` | Existing manifest. |
| Runtime direct dependencies after | `google-genai`, `langchain`, `langchain-core`, `langchain-google-genai`, `pydantic[email]`, `python-dotenv`, `requests` | Curated from notebook/source imports; `dotenv` was replaced with the distribution that supplies its imported module. |
| Tooling moved/added | `jupyterlab`, `ipykernel`, `ipython`, `nbconvert` | Declared as notebook development dependencies; the last three were not direct entries in the original manifest. |
| Added packages | `dnspython==2.9.2`, `email-validator==2.4.0`, `turbohtml==1.17.0` | The first two support `pydantic[email]`; `turbohtml` is transitive to JupyterLab. |
| Removed direct distributions | `dotenv==0.9.9`, `llama-index==0.14.26`, `matplotlib==3.11.2`, `pandas==3.1.0` | `dotenv` is replaced by `python-dotenv`; no notebook/source imports the other three direct packages. |
| Removed transitives / environment-only | `aiohappyeyeballs`, `aiohttp`, `aiosignal`, `aiosqlite`, `banks`, `bleach`, `click`, `cloudpickle`, `contourpy`, `cycler`, `dataclasses-json`, `deprecated`, `dirtyjson`, `fonttools`, `frozenlist`, `fsspec`, `greenlet`, `griffe`, `griffecli`, `griffelib`, `jiter`, `joblib`, `kiwisolver`, `llama-index-core`, `llama-index-embeddings-openai`, `llama-index-instrumentation`, `llama-index-llms-openai`, `llama-index-workflows`, `marshmallow`, `multidict`, `mypy-extensions`, `nest-asyncio`, `networkx`, `nltk`, `numpy`, `openai`, `pillow`, `propcache`, `pyparsing`, `regex`, `setuptools`, `sqlalchemy`, `tiktoken`, `tinycss2`, `tqdm`, `typing-inspect`, `webencodings`, `wrapt`, `yarl` | No project import requires these; they were unneeded transitive subtrees or packages present only in the original environment. |

Version changes (baseline → uv lock):

| Package | Before | After | Note |
| --- | ---: | ---: | --- |
| `argon2-cffi-bindings` | 26.1.0 | 26.2.0 | Transitive |
| `async-lru` | 2.4.0 | 2.5.0 | Transitive |
| `babel` | 2.18.0 | 2.19.0 | Transitive |
| `fastjsonschema` | 2.22.2 | 2.22.3 | Transitive |
| `ipython` | 9.18.0 | 9.19.1 | Notebook tooling |
| `ipython-pygments-lexers` | 1.1.1 | 1.2.0 | Transitive |
| `jedi` | 0.20.1 | 0.20.2 | Transitive |
| `jupyter-builder` | 1.2.4 | 1.3.1 | Transitive |
| `jupyter-server` | 2.21.1 | 2.21.2 | Transitive |
| `jupyterlab` | 4.6.5 | 4.6.7 | Notebook tooling |
| `jupyterlab-server` | 2.28.1 | 2.29.0 | Transitive |
| `nbconvert` | 7.17.2 | 7.18.0 | Notebook tooling |
| `parso` | 0.8.7 | 0.8.8 | Transitive |
| `platformdirs` | 4.14.2 | 4.14.10 | Transitive |
| `pyzmq` | 27.2.0 | 27.3.0 | Transitive |
| `rfc3986-validator` | 1.5.0 | 0.1.1 | Major transitive downgrade; required by the resolved Jupyter stack, not imported by project source; retained after successful environment and notebook checks. |
| `terminado` | 0.18.1 | 0.19.0 | Transitive |
| `tornado` | 6.6 | 6.6.2 | Transitive |
| `wcwidth` | 0.9.4 | 0.9.6 | Transitive |

The initial `soupsieve` comparison was 3.0.4 → 4.1.4. Adding `soupsieve<4` restored 3.0.4, so it is not a remaining version change. There were no major direct-dependency upgrades; `rfc3986-validator` is the one remaining major transitive downgrade.

## Notebook results

| Notebook | Baseline | Under uv | Detail |
| --- | --- | --- | --- |
| `api_integration_adv_handling_of_responses.ipynb` | Cannot run (pre-existing, 12.6s) | Not rerun | Baseline failed with `ModuleNotFoundError: No module named 'google.colab'`. Its first code cell invokes `%pip install`; it was not run after the no-pip cutoff. |
| `function_calling_with_genai.ipynb` | Pass (10.2s) | Pass | — |
| `langchain.ipynb` | Pass (9.3s) | Pass | Deterministic parser output matches the baseline. |
| `sample.ipynb` | Pass (6.2s) | Pass | Setup cell remains silent. Also passed from the freshly recreated `.venv`. |
| `tool_call_with_logs.ipynb` | Pass (15.1s) | Pass | — |
| `tool_calling.ipynb` | Pass (11.4s) | Pass | — |

After runtimes were not separately measured. Headless execution used `uv run python -m nbconvert` and wrote copies under ignored `.migration-after\executed`; original notebook files and metadata remain unchanged. The `jupyter` console shim was blocked by Windows Application Control, so the module entry point was used.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Python pin / project requirement | `.python-version` contains `3.14`; `requires-python` is `>=3.14,<3.15`. The new environment reports `Python 3.14.8`. |
| Lock integrity | `uv lock --check` exited 0 (`Resolved 129 packages`). |
| Clean environment | After moving the locked prior environment aside, `uv sync --locked` created `.venv` with CPython 3.14.8 and installed 124 packages. |
| Package health | `uv pip check`: `Checked 124 packages in 22ms` / `All installed packages are compatible`. |
| Direct imports | Runtime and notebook tooling imports succeeded in both an isolated sync and the rebuilt `.venv`. |
| Python constraint | `uv run --python 3.13 python --version` was rejected as incompatible with `>=3.14,<3.15`. |
| Kernel | Kernelspec `classroom-notebooks` launches `D:\classroom_notebooks\.venv\Scripts\python.exe`; the `python3` kernelspec resource is also under `.venv`. |
| JupyterLab | Server started on `127.0.0.1:8897`; local `/lab` request returned HTTP 200; server was stopped. |
| Notebook diffs | `git diff --stat -- '*.ipynb'` produced no output; `git diff --check` passed. |
| CI/Docker | No CI workflows or Dockerfile existed; README now documents uv setup and Jupyter usage. |

## Deviations and follow-ups

- The requested direct deletion of the old `.venv` hit Windows access-denied errors on locked files, including `_zmq.pyd`. The environment was moved to ignored `.migration-after\locked-venv`, and `uv sync --locked` successfully created a fresh `.venv`; the old locked copy remains preserved in the ignored migration directory.
- The Colab integration notebook remains a pre-existing non-runnable notebook outside Google Colab and was not re-executed because it contains an embedded pip installer. No notebook edits were approved or made.
- Windows Application Control blocks the `jupyter` command shim on this machine. The module entry points work; README documents a JupyterLab fallback.
- Existing notebook kernelspec metadata remains `python3`; the named `classroom-notebooks` kernel is registered and points to the project `.venv`.

## Teammate setup

From the project root, with `uv` installed:

```shell
uv sync --locked
uv run jupyter lab
```

If the Jupyter command shim is blocked by Windows Application Control:

```shell
uv run python -m jupyterlab.labapp --no-browser
```

Register/select the project kernel if needed:

```shell
uv run python -m ipykernel install --user --name classroom-notebooks --display-name "Python (classroom-notebooks)"
```

Manage dependencies with `uv add <package>` or `uv add --dev <package>`; upgrade a locked dependency with `uv lock --upgrade-package <package>`.