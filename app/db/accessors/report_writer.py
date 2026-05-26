import json
from pathlib import Path
from typing import Any


def write_report(report: dict[str, Any], file_path: str | Path) -> None:
    path = Path(file_path)
    with path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
        file.write("\n")


def read_report(file_path: str | Path) -> dict[str, Any]:
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError("report JSON must contain an object")
    return data
