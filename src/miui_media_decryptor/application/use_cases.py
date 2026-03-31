from pathlib import Path


def should_process(path: Path) -> bool:
    return path.is_file() and ".decrypted." not in path.name and not path.name.endswith(".bin.bin")


def fallback_extension(path: Path) -> str:
    lower_name = path.name.lower()
    if "lsav" in lower_name:
        return "jpg"
    if "lsa" in lower_name:
        return "mp4"
    return "bin"

