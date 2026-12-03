"""Choisit la connexion Django à partir de l'environnement du processus."""

from collections.abc import Mapping
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured


def database_settings(env: Mapping[str, str], base_dir: Path) -> dict:
    engine = env.get("DJANGO_DB_ENGINE", "sqlite")
    if engine == "sqlite":
        return {"ENGINE": "django.db.backends.sqlite3", "NAME": base_dir / "db.sqlite3"}
    if engine != "postgresql":
        raise ImproperlyConfigured("DJANGO_DB_ENGINE doit valoir sqlite ou postgresql.")

    keys = ("POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD", "POSTGRES_HOST", "POSTGRES_PORT")
    for key in keys:
        if not env.get(key, "").strip():
            raise ImproperlyConfigured(f"{key} est obligatoire en mode PostgreSQL.")

    port = env["POSTGRES_PORT"]
    if not (port.isascii() and port.isdecimal() and len(port) <= 5 and 1 <= int(port) <= 65535):
        raise ImproperlyConfigured("POSTGRES_PORT doit être un entier de 1 à 65535.")

    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env["POSTGRES_DB"],
        "USER": env["POSTGRES_USER"],
        "PASSWORD": env["POSTGRES_PASSWORD"],
        "HOST": env["POSTGRES_HOST"],
        "PORT": int(port),
    }
