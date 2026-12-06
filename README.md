# Loading the Google API key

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