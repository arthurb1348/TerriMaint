"""Vérifie la sélection du moteur et la connexion réelle choisie pour cette exécution."""

import os
from pathlib import Path

import pytest
from django.core.exceptions import ImproperlyConfigured
from django.db import connection
from terrimaint_api.database import database_settings

POSTGRES_ENV = {
    "DJANGO_DB_ENGINE": "postgresql",
    "POSTGRES_DB": "terrimaint",
    "POSTGRES_USER": "agent_test",
    "POSTGRES_PASSWORD": "test-password-only",
    "POSTGRES_HOST": "127.0.0.1",
    "POSTGRES_PORT": "5432",
}


def test_default_database_is_local_sqlite(tmp_path):
    assert database_settings({}, tmp_path) == {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": tmp_path / "db.sqlite3",
    }


def test_postgresql_configuration(tmp_path):
    assert database_settings(POSTGRES_ENV, tmp_path) == {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "terrimaint",
        "USER": "agent_test",
        "PASSWORD": "test-password-only",
        "HOST": "127.0.0.1",
        "PORT": 5432,
    }


@pytest.mark.parametrize("key", [key for key in POSTGRES_ENV if key.startswith("POSTGRES_")])
def test_missing_postgresql_setting_names_only_the_key(key):
    env = POSTGRES_ENV.copy()
    del env[key]
    with pytest.raises(ImproperlyConfigured) as error:
        database_settings(env, Path("."))
    assert str(error.value) == f"{key} est obligatoire en mode PostgreSQL."


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("POSTGRES_PORT", "0"),
        ("POSTGRES_PORT", "65536"),
        ("POSTGRES_PORT", "port-invalide"),
        ("POSTGRES_HOST", " "),
        ("DJANGO_DB_ENGINE", "postgres://user:secret@host/db"),
    ],
)
def test_invalid_configuration_does_not_disclose_values(key, value):
    with pytest.raises(ImproperlyConfigured) as error:
        database_settings({**POSTGRES_ENV, key: value}, Path("."))
    assert key in str(error.value)
    assert "secret" not in str(error.value)
    assert POSTGRES_ENV["POSTGRES_PASSWORD"] not in str(error.value)


@pytest.mark.django_db
def test_selected_database_answers_sql():
    expected = os.environ.get("DJANGO_DB_ENGINE", "sqlite")
    assert connection.vendor == expected
    with connection.cursor() as cursor:
        if expected == "postgresql":
            cursor.execute("SELECT current_database(), version()")
            name, version = cursor.fetchone()
            assert name == connection.settings_dict["NAME"]
            assert version.startswith("PostgreSQL ")
        else:
            cursor.execute("SELECT sqlite_version()")
            assert cursor.fetchone()[0]
