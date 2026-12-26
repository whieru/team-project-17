from pathlib import Path

import pytest

from tools import config_tool
from tools.config_tool import (
    get_effective_timeout,
    get_max_retries,
    get_request_timeout,
    get_run_mode,
    read_config,
)

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.ini"


def test_service_section_exists():
    config = read_config(CONFIG_PATH)
    assert config.has_section("service")


def test_project_name():
    config = read_config(CONFIG_PATH)
    assert config.get("service", "project") == "lab18_17"


def test_run_mode_is_production():
    assert get_run_mode(read_config(CONFIG_PATH)) == "production"


@pytest.mark.parametrize("value", ["production", "draft"])
def test_run_mode_accepts_allowed_values(tmp_path, value):
    path = tmp_path / "config.ini"
    path.write_text(
        "[service]\n"
        "project = lab18_17\n"
        f"run_mode = {value}\n"
        "timeout = 30\n"
        "max_retries = 3\n",
        encoding="utf-8",
    )
    assert get_run_mode(read_config(path)) == value


def test_run_mode_rejects_unknown_value(tmp_path):
    path = tmp_path / "config.ini"
    path.write_text(
        "[service]\n"
        "project = lab18_17\n"
        "run_mode = staging\n"
        "timeout = 30\n"
        "max_retries = 3\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Unsupported run_mode"):
        get_run_mode(read_config(path))


def test_obsolete_mode_key_is_removed():
    assert not read_config(CONFIG_PATH).has_option("service", "mode")


def test_request_timeout_is_positive():
    assert get_request_timeout(read_config(CONFIG_PATH)) > 0


def test_old_timeout_helper_name_is_removed():
    assert not hasattr(config_tool, "get_timeout")


def test_effective_timeout_adds_shutdown_grace_period():
    assert get_effective_timeout(read_config(CONFIG_PATH)) == 35


def test_max_retries_is_integer():
    assert isinstance(get_max_retries(read_config(CONFIG_PATH)), int)


def test_max_retries_is_not_negative():
    assert get_max_retries(read_config(CONFIG_PATH)) >= 0


def test_missing_file_is_reported(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_config(tmp_path / "missing.ini")
