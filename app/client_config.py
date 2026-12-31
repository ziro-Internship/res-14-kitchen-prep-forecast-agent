
"""Load and validate restaurant-specific configuration."""

import os
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]

VALID_APPROVAL_ACTIONS = {
    "send_message",
    "send_kitchen_message",
    "create_purchase_request",
}


def load_client_config(path=None):
    """Load a client YAML file and validate its settings."""

    if path is None:
        configured_path = os.getenv("CLIENT_CONFIG_PATH")
        path = Path(configured_path) if configured_path else (
            PROJECT_ROOT / "config" / "client.yaml"
        )

    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Client configuration must be a YAML mapping.")

    required_fields = [
        "client_name",
        "business_type",
        "city",
        "language",
        "timezone",
        "contact_hours",
        "currency",
        "needs_approval",
    ]

    missing = [field for field in required_fields if field not in config]
    if missing:
        raise ValueError(f"Missing client settings: {missing}")

    if not isinstance(config["needs_approval"], list):
        raise ValueError("needs_approval must be a YAML list.")

    unknown = set(config["needs_approval"]) - VALID_APPROVAL_ACTIONS
    if unknown:
        raise ValueError(f"Unknown approval actions: {sorted(unknown)}")

    return config
