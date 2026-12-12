# Project Overview and uv Migration Record

This document describes the current notebook project, the tools used to run it,
and the migration work completed to make its Python environment reproducible with
`uv`. The detailed dependency-by-dependency comparison and acceptance evidence
remain in [`UV_MIGRATION_REPORT.md`](UV_MIGRATION_REPORT.md).

## Project at a glance

- **Purpose:** classroom examples for Google Gemini API calls, function/tool
  calling, and LangChain response handling.
- **Project type:** Jupyter notebook workspace; it is not built or installed as a
  distributable Python package.
- **Runtime:** Python 3.14, selected to match the existing environment and
  notebook metadata.
- **Environment manager:** `uv`, with dependency declarations in
  `pyproject.toml`, exact resolved packages in `uv.lock`, and the local virtual
  environment in `.venv`.
- **Shared Python module:** `config.py` loads API keys from environment variables
  or a project-root `.env` file.

## Repository structure

```text
.
├── README.md
├── .gitignore
├── PROJECT_OVERVIEW.md
├── UV_MIGRATION_REPORT.md
├── .python-version
├── pyproject.toml
├── uv.lock
├── config.py
├── api_integration_adv_handling_of_responses.ipynb
├── function_calling_with_genai.ipynb
├── langchain.ipynb
├── sample.ipynb
├── tool_call_with_logs.ipynb
├── tool_calling.ipynb
├── data/       # Listed at the project root; no files were found beneath it
└── models/     # Listed at the project root; no files were found beneath it
```

The `.venv/`, `.ipynb_checkpoints/`, `.env`, and migration execution/baseline
directories are local or sensitive artifacts and are ignored by Git. The
`data/` and `models/` directories were present in the supplied root listing, but
repository file searches returned no files in either directory; this document
does not assume what they will contain.

## Notebook guide

| Notebook | Main purpose | Important dependencies / behavior |
| --- | --- | --- |
| `api_integration_adv_handling_of_responses.ipynb` | Demonstrates Gemini API content generation, system instructions, chat sessions, and an interactive chatbot. | Includes Google Colab-specific setup (`google.colab`) and a `%pip install` cell. It could not run in the ordinary local baseline because `google.colab` is unavailable; it was not re-executed after the migration's no-pip cutoff. |
| `function_calling_with_genai.ipynb` | Shows a Gemini model selecting and invoking a weather lookup function, then using its result in a follow-up response. | Uses the Gemini SDK and an OpenWeatherMap weather lookup/API key. |
| `langchain.ipynb` | Demonstrates structured extraction and response parsing with LangChain and Pydantic models. | Uses `langchain-core` and `pydantic`; includes a deliberately invalid priority example that raises an `OutputParserException`. |
| `sample.ipynb` | Starter notebook with introductory Jupyter/PyCharm guidance and an API-key setup example. | Imports `get_google_api_key` from `config.py`. |
| `tool_call_with_logs.ipynb` | Demonstrates a math agent, tool-call logging, chained calculations, and handling division by zero. | Uses the Google Gemini/LangChain tool-calling stack. |
| `tool_calling.ipynb` | Demonstrates a Gemini agent using arithmetic tools to perform a sequence of calculations. | Uses the Google API key and tool/function calling. |

Notebook source cells, outputs, and kernelspec metadata were not changed during
the migration. The existing kernelspec name is `python3`; a separately
registered `classroom-notebooks` kernel points to the project `.venv`.

## Shared configuration and credentials

`config.py` exposes `get_google_api_key()` and `get_weather_api_key()`. Each
function loads `.env` values with `python-dotenv`, reads the corresponding
environment variable, and raises a clear `RuntimeError` if the key is missing.
Create `.env` at the repository root as needed, for example:

```dotenv
GOOGLE_API_KEY=your-key-here
WEATHER_API_KEY=your-weather-key-here
```

`.env` is ignored by Git. Do not commit credentials; environment variables can
also be configured outside the file.

## Runtime and dependency tools

### Python and `uv`

- `.python-version` pins the Python minor version to `3.14`.
- `pyproject.toml` requires `>=3.14,<3.15` and sets `tool.uv.package = false`.
- Runtime dependencies are declared in `[project].dependencies`:
  `google-genai`, `langchain`, `langchain-core`, `langchain-google-genai`,
  `pydantic[email]`, `python-dotenv`, and `requests`.
- Notebook/development tools are in the `dev` dependency group:
  `ipykernel`, `ipython`, `jupyterlab`, and `nbconvert`.
- `uv.lock` records resolved versions, hashes, and platform-specific resolution
  data. `soupsieve<4` is retained as a resolver constraint to preserve the
  baseline major version.

### Notebook and application libraries

- **JupyterLab** provides the interactive notebook interface.
- **IPython** and **ipykernel** provide the interactive shell and kernel.
- **nbconvert** executes notebooks headlessly for validation.
- **Google GenAI SDK** provides Gemini model/API access.
- **LangChain / LangChain Core / LangChain Google GenAI** support chains,
  structured response parsing, and tool-calling examples.
- **Pydantic** defines and validates structured data models.
- **python-dotenv** loads local credentials; **requests** supports HTTP/API
  examples.

## Migration work completed

1. Reviewed the existing project configuration and imports. The existing
   `pyproject.toml` was the dependency manifest; no `requirements*.txt`, CI
   workflow, Dockerfile, or other pip-based environment definition was found.
2. Recorded a baseline using Python 3.14.8 and the then-installed packages. Five
   notebooks passed; the Colab integration notebook could not run locally due to
   its `google.colab` import.
3. Pinned Python 3.14 and constrained the project to that minor release. The
   interpreter selection is enforced by both `.python-version` and
   `requires-python`.
4. Curated direct dependencies from project/notebook use, separated notebook
   tooling into the `dev` group, and generated `uv.lock`. Unused direct
   dependencies from the previous configuration were not carried forward.
5. Synchronized a clean uv-managed `.venv`, registered the project kernel, and
   used that environment for notebook and application checks.
6. Updated the setup guidance and recorded package-level details, validation,
   exceptions, and handoff commands in `README.md` and
   `UV_MIGRATION_REPORT.md`.

### Validation snapshot

- `uv lock --check` passed.
- `uv sync --locked` created the environment with CPython 3.14.8 and installed
  124 packages on the validation machine.
- `uv pip check` reported that all installed packages are compatible.
- Imports for the declared runtime and notebook-tooling dependencies succeeded.
- Five notebooks that passed in the baseline also passed under `uv`; the
  LangChain parser behavior matched the baseline.
- The named `classroom-notebooks` kernel resolves to
  `.venv\Scripts\python.exe` on Windows. JupyterLab started and its local `/lab`
  endpoint returned HTTP 200.
- No notebook diffs were present. The Colab-dependent notebook remains an
  environment-specific exception, not a migration regression.

On the Windows validation host, Application Control blocked the `jupyter`
console-script shim. The Python module entry point worked, and is documented as
the fallback below. Full command output, the dependency comparison, and
notebook-by-notebook results are in `UV_MIGRATION_REPORT.md`.

## Setup and everyday commands

Install the locked environment from the project root:

```shell
uv sync --locked
```

Start JupyterLab:

```shell
uv run jupyter lab
```

If the Jupyter command shim is blocked by Windows Application Control, use:

```shell
uv run python -m jupyterlab.labapp --no-browser
```

Register the named project kernel if it is not already available:

```shell
uv run python -m ipykernel install --user --name classroom-notebooks --display-name "Python (classroom-notebooks)"
```

Add dependencies through `uv` and commit the manifest and lockfile together:

```shell
uv add <package>
uv add --dev <package>
uv lock --upgrade-package <package>
```

## Known limitations and follow-ups

- The Colab integration notebook expects Google Colab and contains an embedded
  `%pip install` cell. It was not altered, and local uv validation did not run
  that notebook.
- Existing notebook kernelspec metadata remains `python3`; the named project
  kernel is registered separately. No notebook metadata was changed without
  approval.
- Windows Application Control may require the Jupyter module fallback shown
  above.
- No CI or Docker configuration existed to migrate. If either is introduced,
  configure it to install with `uv sync --locked` and invoke project tools via
  `uv run`.