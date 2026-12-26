"""Helpers for reading the text configuration used in lab 18."""

from configparser import ConfigParser
from pathlib import Path

VALID_RUN_MODES = {"production", "draft"}


def read_config(path: str | Path = "config.ini") -> ConfigParser:
    """Read config.ini and ensure that the [service] section exists."""
    parser = ConfigParser()
    if not parser.read(path, encoding="utf-8"):
        raise FileNotFoundError(f"Configuration file not found: {path}")
    if not parser.has_section("service"):
        raise ValueError("Configuration section [service] is missing")
    return parser


def get_run_mode(config: ConfigParser) -> str:
    """Return a validated service run mode."""
    value = config.get("service", "run_mode")
    if value not in VALID_RUN_MODES:
        allowed = ", ".join(sorted(VALID_RUN_MODES))
        raise ValueError(f"Unsupported run_mode {value!r}; allowed: {allowed}")
    return value


def get_request_timeout(config: ConfigParser) -> int:
    """Return the request timeout in seconds."""
    return config.getint("service", "timeout")


def get_effective_timeout(config: ConfigParser) -> int:
    """Return timeout including a five-second graceful shutdown grace period."""
    return get_request_timeout(config) + 5


def get_max_retries(config: ConfigParser) -> int:
    """Return the configured retry limit."""
    return config.getint("service", "max_retries")
