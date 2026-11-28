"""核对资料交换包与原文读取。"""

import json
from pathlib import Path
import subprocess
import sys
import unittest

from inspect_inputs import read_records

PACKAGE = Path(__file__).resolve().parents[1] / "materials" / "inbox.json"


class InputPackageTests(unittest.TestCase):
    def test_document_identifiers_and_references(self):
        records = read_records(PACKAGE)
        identifiers = {item["id"] for item in records}
        self.assertEqual(len(records), len(identifiers))
        self.assertEqual([item["received_order"] for item in records], list(range(1, len(records) + 1)))
        for item in records:
            with self.subTest(record=item["id"]):
                self.assertTrue(item["text"].strip())
                self.assertTrue(item["namespace"])
                self.assertNotIn(item["id"], item["references"])
                self.assertLessEqual(set(item["references"]), identifiers)

    def test_referenced_text_can_be_read_verbatim(self):
        records = {item["id"]: item for item in read_records(PACKAGE)}
        excerpts = [('r10', 'r09', '改到梧桐厅'), ('r11', 'r10', '第3轮回复'), ('r16', 'r10', '19:10'), ('r18', 'r10', '我要参加映后提问')]
        for record_id, reference, excerpt in excerpts:
            with self.subTest(record=record_id):
                self.assertIn(reference, records[record_id]["references"])
                self.assertIn(excerpt, records[record_id]["text"])
        record_id = "r10"
        process = subprocess.run(
            [sys.executable, "inspect_inputs.py", str(PACKAGE), "--record", record_id],
            check=True, capture_output=True, text=True, encoding="utf-8",
            cwd=PACKAGE.parents[1],
        )
        self.assertEqual(json.loads(process.stdout), records[record_id])
