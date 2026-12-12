# Loading the Google API key

For a repository layout, notebook descriptions, and a summary of the uv migration,
see [the project overview](PROJECT_OVERVIEW.md).

Store the key in the project-root `.env` file:

```dotenv
GOOGLE_API_KEY=your-key-here
```

In any notebook in this repository, load it with:

```python
from config import get_google_api_key

GOOGLE_API_KEY = get_google_api_key()
```

The helper raises a `RuntimeError` if the key is not configured. The `.env`
file is ignored by Git; do not commit API keys.

## Set up the notebook environment

This repository is a notebook project, not an installable Python package. Python
3.14 is pinned in `.python-version`, and `pyproject.toml` restricts the project
to Python `>=3.14,<3.15`. From the project root, install the locked dependencies:

```shell
uv sync --locked
```

Launch JupyterLab from the uv-managed environment:

```shell
uv run jupyter lab
```

If the `jupyter` command shim is blocked by Windows Application Control, use the
Python module entry point instead:

```shell
uv run python -m jupyterlab.labapp --no-browser
```

The notebooks retain their existing `python3` kernelspec metadata. Launching
JupyterLab through `uv run` makes the project `.venv` available to that kernel.
To register the named project kernel for selection in Jupyter, run:

```shell
uv run python -m ipykernel install --user --name classroom-notebooks --display-name "Python (classroom-notebooks)"
```

Add runtime or notebook-development dependencies with `uv add <package>` or
`uv add --dev <package>`, respectively. Upgrade a dependency and update the lock
with `uv lock --upgrade-package <package>`. Commit `pyproject.toml` and `uv.lock`
together so the environment remains reproducible.