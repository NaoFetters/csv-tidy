import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import csv_tidy


class CsvTidyTests(unittest.TestCase):
    def test_clean_header(self):
        self.assertEqual(
            csv_tidy.clean_header([" First Name ", "First Name", ""]),
            ["first_name", "first_name_2", "column_3"],
        )

    def test_clean_rows(self):
        rows = [[" a ", " b "], ["", "  "], ["a", "b"]]
        self.assertEqual(csv_tidy.clean_rows(rows), [["a", "b"], ["a", "b"]])
        self.assertEqual(csv_tidy.clean_rows(rows, dedupe=True), [["a", "b"]])

    def test_clean_csv_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "messy.csv"
            dst = Path(tmp) / "clean.csv"
            src.write_text(
                " Name , Age \n Alice , 30 \n\n Alice , 30 \n Bob , 25 \n",
                encoding="utf-8",
            )
            count = csv_tidy.clean_csv(str(src), str(dst), dedupe=True)
            self.assertEqual(count, 2)
            with dst.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.reader(handle))
            self.assertEqual(
                rows, [["name", "age"], ["Alice", "30"], ["Bob", "25"]]
            )


if __name__ == "__main__":
    unittest.main()
