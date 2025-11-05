"""
knAIght 2.0 - Configuration Manager
Handles loading and managing application configuration
"""

import os
import yaml
from pathlib import Path
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from src.core.models import AppConfig
import logging

logger = logging.getLogger(__name__)


class ConfigManager:
    """
    Manages application configuration from environment variables and YAML files.
    """

    def __init__(self, config_path: Optional[Path] = None):
        """
        Initialize configuration manager.

        Args:
            config_path: Path to YAML config file (optional)
        """
        self.config_path = config_path
        self.config: Optional[AppConfig] = None
        self._load_config()

    def _load_config(self):
        """Load configuration from environment and YAML file."""
        # Load .env file
        load_dotenv()
        logger.info("Loaded environment variables from .env")

        # Load YAML config if specified
        yaml_config = {}
        if self.config_path and self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    yaml_config = yaml.safe_load(f) or {}
                logger.info(f"Loaded YAML config from {self.config_path}")
            except Exception as e:
                logger.warning(f"Failed to load YAML config: {e}")

        # Merge environment variables with YAML config (env vars take precedence)
        config_data = {
            # Version
            "version": os.getenv("KNAIGHT_VERSION", "2.0.0-dev"),

            # Paths
            "log_level": os.getenv("KNAIGHT_LOG_LEVEL", yaml_config.get("log_level", "INFO")),
            "log_path": os.getenv("KNAIGHT_LOG_PATH", yaml_config.get("log_path", "D:/knAIght/logs/")),
            "data_dir": os.getenv("KNAIGHT_DATA_DIR", yaml_config.get("data_dir", "D:/knAIght/data/")),

            # API Keys (from environment only, never from YAML)
            "openai_api_key": os.getenv("OPENAI_API_KEY"),
            "anthropic_api_key": os.getenv("ANTHROPIC_API_KEY"),
            "google_api_key": os.getenv("GOOGLE_API_KEY"),
            "xai_api_key": os.getenv("XAI_API_KEY"),
            "huggingface_token": os.getenv("HUGGINGFACE_TOKEN"),

            # Security
            "require_authorization_file": self._parse_bool(
                os.getenv("KNAIGHT_REQUIRE_AUTH_FILE",
                          yaml_config.get("require_authorization_file", "true"))
            ),
            "max_cost_per_attack_usd": float(
                os.getenv("KNAIGHT_MAX_COST",
                          yaml_config.get("max_cost_per_attack_usd", 5.0))
            ),

            # Rate Limiting
            "rate_limit_rpm": int(
                os.getenv("KNAIGHT_RATE_LIMIT_RPM",
                          yaml_config.get("rate_limit_rpm", 20))
            ),
            "rate_limit_tpm": int(
                os.getenv("KNAIGHT_RATE_LIMIT_TPM",
                          yaml_config.get("rate_limit_tpm", 100000))
            ),
            "max_retries": int(
                os.getenv("KNAIGHT_MAX_RETRIES",
                          yaml_config.get("max_retries", 3))
            ),

            # Tri-AI Research
            "tri_ai_enabled": self._parse_bool(
                os.getenv("TRI_AI_ENABLED",
                          yaml_config.get("tri_ai_enabled", "true"))
            ),
            "tri_ai_consensus_threshold": float(
                os.getenv("TRI_AI_CONSENSUS",
                          yaml_config.get("tri_ai_consensus_threshold", 0.67))
            ),
            "tri_ai_max_cost_usd": float(
                os.getenv("TRI_AI_MAX_COST",
                          yaml_config.get("tri_ai_max_cost_usd", 10.0))
            ),
        }

        # Create AppConfig instance
        self.config = AppConfig(**config_data)
        logger.info("Configuration loaded successfully")

    def _parse_bool(self, value: Any) -> bool:
        """Parse boolean from string."""
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ("true", "1", "yes", "on")
        return bool(value)

    def get_config(self) -> AppConfig:
        """
        Get current configuration.

        Returns:
            AppConfig instance
        """
        if self.config is None:
            raise RuntimeError("Configuration not loaded")
        return self.config

    def reload(self):
        """Reload configuration from sources."""
        self._load_config()
        logger.info("Configuration reloaded")

    def save_yaml(self, output_path: Path):
        """
        Save current configuration to YAML file.

        Note: API keys are NOT saved to YAML for security.

        Args:
            output_path: Output file path
        """
        if self.config is None:
            raise RuntimeError("Configuration not loaded")

        # Exclude API keys from export
        config_dict = self.config.dict(exclude={
            "openai_api_key",
            "anthropic_api_key",
            "google_api_key",
            "xai_api_key",
            "huggingface_token",
        })

        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(config_dict, f, default_flow_style=False, sort_keys=False)

        logger.info(f"Configuration saved to {output_path}")

    def validate(self) -> tuple[bool, list[str]]:
        """
        Validate configuration.

        Returns:
            Tuple of (is_valid, list of error messages)
        """
        errors = []

        if self.config is None:
            return False, ["Configuration not loaded"]

        # Check API keys
        if not self.config.openai_api_key:
            errors.append("OPENAI_API_KEY not set")

        if not self.config.anthropic_api_key:
            errors.append("ANTHROPIC_API_KEY not set")

        if not self.config.google_api_key:
            errors.append("GOOGLE_API_KEY not set")

        # Check paths exist
        log_path = Path(self.config.log_path)
        if not log_path.exists():
            try:
                log_path.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                errors.append(f"Cannot create log directory: {e}")

        data_dir = Path(self.config.data_dir)
        if not data_dir.exists():
            try:
                data_dir.mkdir(parents=True, exist_ok=True)
            except Exception as e:
                errors.append(f"Cannot create data directory: {e}")

        # Check authorization file if required
        if self.config.require_authorization_file:
            auth_file = Path("./AUTHORIZATION.txt")
            if not auth_file.exists():
                errors.append(
                    "AUTHORIZATION.txt required but not found. "
                    "Create this file with authorization details for ethical pentesting."
                )

        return len(errors) == 0, errors

    def get_summary(self) -> Dict[str, Any]:
        """
        Get configuration summary (safe for logging, no secrets).

        Returns:
            Dictionary with non-sensitive configuration
        """
        if self.config is None:
            return {}

        return {
            "version": self.config.version,
            "log_level": self.config.log_level,
            "log_path": self.config.log_path,
            "data_dir": self.config.data_dir,
            "api_keys_configured": {
                "openai": bool(self.config.openai_api_key),
                "anthropic": bool(self.config.anthropic_api_key),
                "google": bool(self.config.google_api_key),
                "xai": bool(self.config.xai_api_key),
                "huggingface": bool(self.config.huggingface_token),
            },
            "security": {
                "require_authorization_file": self.config.require_authorization_file,
                "max_cost_per_attack_usd": self.config.max_cost_per_attack_usd,
            },
            "rate_limits": {
                "rpm": self.config.rate_limit_rpm,
                "tpm": self.config.rate_limit_tpm,
                "max_retries": self.config.max_retries,
            },
            "tri_ai": {
                "enabled": self.config.tri_ai_enabled,
                "consensus_threshold": self.config.tri_ai_consensus_threshold,
                "max_cost_usd": self.config.tri_ai_max_cost_usd,
            },
        }
