from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class MediaDecryptResult:
    source_path: Path
    output_path: Path
    detected_extension: str

