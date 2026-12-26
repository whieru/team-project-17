from pathlib import Path

import pytest

from tools.config_tool import get_max_retries, get_timeout, read_config

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.ini"


def test_service_section_exists():
    config = read_config(CONFIG_PATH)
    assert config.has_section("service")


def test_project_name():
    config = read_config(CONFIG_PATH)
    assert config.get("service", "project") == "lab18_17"


def test_run_mode_is_allowed():
    config = read_config(CONFIG_PATH)
    assert config.get("service", "run_mode") in {"draft", "production"}


def test_run_mode_is_production():
    config = read_config(CONFIG_PATH)
    assert config.get("service", "run_mode") == "production"


def test_timeout_is_positive():
    assert get_timeout(read_config(CONFIG_PATH)) > 0


def test_max_retries_is_integer():
    assert isinstance(get_max_retries(read_config(CONFIG_PATH)), int)


def test_missing_file_is_reported(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_config(tmp_path / "missing.ini")
