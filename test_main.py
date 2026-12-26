import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_reorder(self):
        self.assertEqual(analyze("id,x\na,1\n---\nx,id\n1,a")["changed"], {})

    def test_duplicate(self):
        self.assertRaises(ValueError, analyze, "id\na\na\n---\nid")

    def test_change(self):
        self.assertEqual(analyze("id,x\na,1\n---\nid,x\na,2")["changed"], {"a":["x"]})
