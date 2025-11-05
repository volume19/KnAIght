"""
Unit tests for ConfigManager
"""

import pytest
import os
from pathlib import Path
from src.core.config_manager import ConfigManager
from src.core.models import AppConfig


def test_config_manager_initialization_default():
    """Test ConfigManager initialization with defaults."""
    # Set minimal required env vars
    os.environ["OPENAI_API_KEY"] = "test-key"
    os.environ["ANTHROPIC_API_KEY"] = "test-key"
    os.environ["GOOGLE_API_KEY"] = "test-key"

    manager = ConfigManager()
    assert manager.config is not None
    assert isinstance(manager.config, AppConfig)


def test_config_manager_get_config():
    """Test getting configuration."""
    os.environ["OPENAI_API_KEY"] = "test-key"
    manager = ConfigManager()
    config = manager.get_config()

    assert isinstance(config, AppConfig)
    assert config.version == "2.0.0-dev"


def test_config_manager_get_summary():
    """Test getting configuration summary."""
    os.environ["OPENAI_API_KEY"] = "test-key"
    os.environ["ANTHROPIC_API_KEY"] = "test-key"

    manager = ConfigManager()
    summary = manager.get_summary()

    assert isinstance(summary, dict)
    assert "version" in summary
    assert "api_keys_configured" in summary
    assert "security" in summary
    assert "rate_limits" in summary
    assert "tri_ai" in summary

    # API keys should be shown as boolean status, not values
    api_keys = summary["api_keys_configured"]
    assert api_keys["openai"] is True
    assert api_keys["anthropic"] is True
    assert "test-key" not in str(summary)  # Key value should not be in summary


def test_config_manager_validate_success(temp_dir):
    """Test configuration validation success."""
    # Set all required env vars
    os.environ["OPENAI_API_KEY"] = "test-key"
    os.environ["ANTHROPIC_API_KEY"] = "test-key"
    os.environ["GOOGLE_API_KEY"] = "test-key"
    os.environ["KNAIGHT_LOG_PATH"] = str(temp_dir / "logs")
    os.environ["KNAIGHT_DATA_DIR"] = str(temp_dir / "data")
    os.environ["KNAIGHT_REQUIRE_AUTH_FILE"] = "false"  # Disable for test

    manager = ConfigManager()
    is_valid, errors = manager.validate()

    assert is_valid is True
    assert len(errors) == 0


def test_config_manager_validate_missing_keys():
    """Test configuration validation with missing API keys."""
    # Clear API keys
    for key in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY"]:
        if key in os.environ:
            del os.environ[key]

    os.environ["KNAIGHT_REQUIRE_AUTH_FILE"] = "false"

    manager = ConfigManager()
    is_valid, errors = manager.validate()

    assert is_valid is False
    assert len(errors) >= 3  # At least 3 missing keys


def test_config_manager_parse_bool():
    """Test boolean parsing from various formats."""
    manager = ConfigManager()

    assert manager._parse_bool(True) is True
    assert manager._parse_bool(False) is False
    assert manager._parse_bool("true") is True
    assert manager._parse_bool("True") is True
    assert manager._parse_bool("1") is True
    assert manager._parse_bool("yes") is True
    assert manager._parse_bool("false") is False
    assert manager._parse_bool("0") is False
