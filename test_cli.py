"""Exercise the actual command with temporary files only."""
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class CommandTests(unittest.TestCase):
    def invoke(self, source):
        return subprocess.run(
            [sys.executable, str(Path(__file__).with_name("subshift.py")), str(source), "500"],
            capture_output=True, timeout=10,
        )

    def test_preserve_source_and_existing_output(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "影片 01.srt"
            target = source.with_suffix(".shifted.srt")
            data = b"1\r\n00:00:01,000 --> 00:00:02,000\r\nHello\r\n"
            source.write_bytes(data)
            first = self.invoke(source)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(target.read_bytes(), data.replace(b",000", b",500"))
            target.write_bytes(b"keep me")
            self.assertNotEqual(self.invoke(source).returncode, 0)
            self.assertEqual(target.read_bytes(), b"keep me")
            self.assertEqual(source.read_bytes(), data)

    def test_invalid_input_leaves_no_output(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "bad.srt"
            source.write_bytes(b"invalid")
            self.assertNotEqual(self.invoke(source).returncode, 0)
            self.assertFalse(source.with_suffix(".shifted.srt").exists())
