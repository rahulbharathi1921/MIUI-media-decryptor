import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from miui_media_decryptor.application.use_cases import fallback_extension


class MIUIMediaDecryptorTests(unittest.TestCase):
    def test_fallback_extension_uses_filename_hint(self) -> None:
        self.assertEqual(fallback_extension(Path("video.lsa")), "mp4")
        self.assertEqual(fallback_extension(Path("photo.lsav")), "jpg")


if __name__ == "__main__":
    unittest.main()
