"""Helpers for reading the text configuration used in lab 18."""

from configparser import ConfigParser
from pathlib import Path


def read_config(path: str | Path = "config.ini") -> ConfigParser:
    """Read config.ini and ensure that the [service] section exists."""
    parser = ConfigParser()
    if not parser.read(path, encoding="utf-8"):
        raise FileNotFoundError(f"Configuration file not found: {path}")
    if not parser.has_section("service"):
        raise ValueError("Configuration section [service] is missing")
    return parser


def get_timeout(config: ConfigParser) -> int:
    """Return the request timeout in seconds."""
    return config.getint("service", "timeout")


def get_max_retries(config: ConfigParser) -> int:
    """Return the configured retry limit."""
    return config.getint("service", "max_retries")
