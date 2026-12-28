from collections.abc import Callable
from pathlib import Path

from .ai_io import attempt_path, read_json_object
from .models import AIRequest

AIProvider = Callable[[AIRequest], dict]


def read_saved_response(request: AIRequest, ai_dir: Path) -> dict:
    directory = attempt_path(ai_dir, request.stage, request.evidence_id)
    return read_json_object(directory / "response.txt")
