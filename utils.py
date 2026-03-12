"""Python utility functions for common tasks."""
import json
import csv
from datetime import datetime
from pathlib import Path


def read_json(path: str) -> dict:
    """Read and parse a JSON file."""
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_json(path: str, data: dict, indent: int = 2) -> None:
    """Write data to a JSON file with indentation."""
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv(path: str) -> list[dict]:
    """Read a CSV file and return list of dicts."""
    with open(path, 'r', encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def format_date(dt: datetime, fmt: str = '%Y-%m-%d') -> str:
    """Format a datetime object to string."""
    return dt.strftime(fmt)


def flatten_dict(d: dict, parent_key: str = '', sep: str = '.') -> dict:
    """Flatten a nested dictionary."""
    items = []
    for k, v in d.items():
        new_key = f'{parent_key}{sep}{k}' if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)
