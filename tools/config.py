"""
Configuration management for GoogleADK.
Loads configuration from config.json instead of .env files.
"""

import json
import os
from typing import Any, Dict, Optional


class Config:
    """Load and manage configuration from JSON file."""

    def __init__(self, config_path: str = "config.json"):
        """
        Initialize config manager.
        
        Args:
            config_path: Path to the config.json file (relative or absolute)
        """
        self.config_path = config_path
        self.config: Dict[str, Any] = {}
        self.load()

    def load(self) -> None:
        """Load configuration from JSON file."""
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}\n"
                "Please create config.json in the project root."
            )

        try:
            with open(self.config_path, "r") as f:
                self.config = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in config file: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation.
        
        Example:
            config.get("ollama.model") -> "mistral"
            config.get("ollama.temperature") -> 0.7
        """
        keys = key.split(".")
        value = self.config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default

        return value if value is not None else default

    def get_ollama_config(self) -> Dict[str, Any]:
        """Get Ollama configuration."""
        return self.config.get("ollama", {})

    def get_google_config(self) -> Dict[str, Any]:
        """Get Google Generative AI configuration."""
        return self.config.get("google_generative_ai", {})


# Global config instance
_config: Optional[Config] = None


def get_config() -> Config:
    """Get or create global config instance."""
    global _config
    if _config is None:
        # Find config.json in project root
        config_path = "config.json"
        if not os.path.exists(config_path):
            # Try parent directory if running from subdirectory
            config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")

        _config = Config(config_path)
    return _config
