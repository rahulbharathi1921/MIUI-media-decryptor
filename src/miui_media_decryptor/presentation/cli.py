import os
from pathlib import Path

import typer

from miui_media_decryptor.application.use_cases import should_process
from miui_media_decryptor.infrastructure.decryptor import decrypt_media_file

app = typer.Typer(help="Batch decrypt MIUI encrypted media files.")

DEFAULT_KEY = "0123456789abcdef"
DEFAULT_IV = "0000000000000000"


@app.command()
def decrypt(
    input_dir: Path = typer.Argument(..., exists=True, file_okay=False, help="Directory containing encrypted media."),
    output_dir: Path = typer.Option(Path("store"), "--output-dir", help="Directory for decrypted media."),
    key: str = typer.Option(os.getenv("MIUI_MEDIA_KEY", DEFAULT_KEY), "--key", help="16-byte AES key."),
    iv: str = typer.Option(os.getenv("MIUI_MEDIA_IV", DEFAULT_IV), "--iv", help="16-byte CTR initial value."),
    cleanup: bool = typer.Option(False, "--cleanup", help="Delete duplicate .bin.bin files after successful processing."),
) -> None:
    key_bytes = key.encode("utf-8")
    iv_bytes = iv.encode("utf-8")
    if len(key_bytes) != 16 or len(iv_bytes) != 16:
        raise typer.BadParameter("Key and IV must each be exactly 16 bytes.")

    processed = 0
    removed = 0
    for path in sorted(input_dir.iterdir()):
        if not should_process(path):
            if cleanup and path.name.endswith(".bin.bin"):
                path.unlink(missing_ok=True)
                removed += 1
            continue
        result = decrypt_media_file(path, output_dir, key_bytes, iv_bytes)
        typer.echo(f"Decrypted: {result.source_path.name} -> {result.output_path}")
        processed += 1
    typer.echo(f"Processed {processed} media files.")
    if cleanup:
        typer.echo(f"Removed {removed} duplicate .bin.bin files.")


def main() -> None:
    app()


if __name__ == "__main__":
    main()

