"""Development settings."""
from .base import *  # noqa: F401,F403

DEBUG = True
ALLOWED_HOSTS = ["*"]

# Use whitenoise plain storage in dev (no manifest required for unbuilt assets)
STORAGES["staticfiles"]["BACKEND"] = (  # noqa: F405
    "whitenoise.storage.CompressedStaticFilesStorage"
)

INTERNAL_IPS = ["127.0.0.1"]
