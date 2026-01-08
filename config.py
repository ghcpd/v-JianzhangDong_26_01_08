import os
from typing import Final

# Read configuration from environment with safe defaults for local dev.
DATABASE_URL: Final = os.environ.get("DATABASE_URL", "sqlite:///./data.db")
# SECRET_KEY should be provided via environment in production — fallback is insecure and only for local dev/tests
SECRET_KEY: Final = os.environ.get("SECRET_KEY", "dev-secret-key-please-change")

# Other runtime-configurable settings
FLASK_HOST: Final = os.environ.get("FLASK_HOST", "0.0.0.0")
FLASK_PORT: Final = int(os.environ.get("FLASK_PORT", "5000"))
FLASK_DEBUG: Final = os.environ.get("FLASK_DEBUG", "0") == "1"

