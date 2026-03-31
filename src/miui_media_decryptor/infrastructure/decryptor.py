from pathlib import Path

import filetype
from Crypto.Cipher import AES

from miui_media_decryptor.application.use_cases import fallback_extension
from miui_media_decryptor.domain.models import MediaDecryptResult


def decrypt_media_file(source_path: Path, output_dir: Path, key: bytes, iv: bytes) -> MediaDecryptResult:
    cipher = AES.new(key, AES.MODE_CTR, nonce=b"", initial_value=iv)
    decrypted = cipher.decrypt(source_path.read_bytes())
    kind = filetype.guess(decrypted)
    extension = kind.extension if kind else fallback_extension(source_path)

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{source_path.stem}.decrypted.{extension}"
    output_path.write_bytes(decrypted)
    return MediaDecryptResult(source_path=source_path, output_path=output_path, detected_extension=extension)

