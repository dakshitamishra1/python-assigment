import json
from pathlib import Path
from typing import Any

from app.schemas.delivery import DeliveryInput


def load_json_file(file_path: str | Path) -> dict[str, Any]:
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError("delivery input JSON must contain an object")
    return data


def load_delivery_input(file_path: str | Path) -> DeliveryInput:
    return DeliveryInput.model_validate(load_json_file(file_path))
