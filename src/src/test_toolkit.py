import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from inventory import get_file_inventory
from hash_calculator import calculate_hash
from metadata_collector import collect_metadata
from integrity_checker import check_integrity
class TestToolkit(unittest.TestCase):
    def setUp(self):
        self.folder = Path("test_files")
        self.folder.mkdir(exist_ok=True)
        self.file = self.folder / "sample.txt"
        self.file.write_text("Digital Forensics Toolkit", encoding="utf-8")

    def tearDown(self):
        for file in self.folder.iterdir():
            file.unlink()
        self.folder.rmdir()

    def test_inventory(self):
        result = get_file_inventory(self.folder)
        self.assertEqual(len(result), 1)

    def test_hash(self):
        result = calculate_hash(self.file)
        self.assertEqual(len(result), 64)

    def test_metadata(self):
        result = collect_metadata(self.file)
        self.assertEqual(result["file_name"], "sample.txt")

    def test_integrity(self):
        original_hash = calculate_hash(self.file)
        self.assertTrue(check_integrity(self.file, original_hash))

if __name__ == "__main__":
    unittest.main()
