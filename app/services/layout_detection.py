from pathlib import Path


def detect_layout(file_path: Path) -> list[dict]:
    # Placeholder for YOLOv8 integration.
    return [{"label": "text_region", "bbox": [0, 0, 100, 100], "source": str(file_path)}]
