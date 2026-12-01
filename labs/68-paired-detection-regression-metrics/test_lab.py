from lab import compare
import unittest
class Tests(unittest.TestCase):
    def test_tradeoff(self):
        self.assertEqual(compare({"a":True,"b":False},{"a":False,"b":False},{"a":True,"b":True}),{"improved":["a"],"regressed":["b"],"unchanged":[]})
    def test_same(self):
        self.assertEqual(compare({"a":True},{"a":True},{"a":True})["unchanged"],["a"])
    def test_missing(self):
        with self.assertRaises(ValueError): compare({"a":True},{},{"a":True})
    def test_type(self):
        with self.assertRaises(ValueError): compare({"a":1},{"a":True},{"a":True})

if __name__ == '__main__':
    unittest.main()
