import json
from pathlib import Path
from typing import Union
from data import Transcript

def save(
    transcript: Transcript,
    output_dir: Union[str, Path] = "data/output"
):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Сохраняем транскрипцию
    transcript_dict = {
        "language": transcript.language,
        "segments": [
            {
                "start": seg.start,
                "end": seg.end,
                "text": seg.text
            }
            for seg in transcript.segments
        ]
    }
    with open(output_path / "transcript.json", "w", encoding="utf-8") as f:
        json.dump(transcript_dict, f, ensure_ascii=False, indent=2)