"""Question metadata and scales shared by ranking and scoring."""

import json
from pathlib import Path


_DATA = Path(__file__).resolve().parent / "data"
QUESTIONS = {
    q["id"]: q for q in json.loads((_DATA / "question-bank.json").read_text(encoding="utf-8"))
}
SCALES = json.loads((_DATA / "measurement-scales.json").read_text(encoding="utf-8"))
