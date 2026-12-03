import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import testedits as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertTrue(gate.ship(folder, "src/lease.py")["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            result = gate.ship(folder, "tests/test_lease.py")
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())


if __name__ == "__main__":
    unittest.main()
