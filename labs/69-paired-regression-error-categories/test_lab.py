import unittest
from lab import classify

class Tests(unittest.TestCase):
    def test_all_categories(self):
        labels=dict(a=True,b=False,c=True,d=False,e=True,f=False)
        before=dict(a=False,b=True,c=True,d=False,e=True,f=True)
        after=dict(a=True,b=False,c=False,d=True,e=True,f=True)
        self.assertEqual(classify(labels,before,after),{
            "fixed_fn":["a"],"fixed_fp":["b"],"new_fn":["c"],"new_fp":["d"],
            "unchanged_correct":["e"],"unchanged_wrong":["f"]})
    def test_empty(self):
        self.assertTrue(all(not v for v in classify({}, {}, {}).values()))
    def test_mismatch(self):
        with self.assertRaises(ValueError): classify({"a":True},{},{"a":True})
    def test_non_boolean(self):
        with self.assertRaises(ValueError): classify({"a":True},{"a":1},{"a":True})
    def test_partition(self):
        labels={"a":False,"b":True}
        result=classify(labels,labels,{"a":True,"b":False})
        self.assertEqual(sorted(x for group in result.values() for x in group),["a","b"])

if __name__ == "__main__":
    unittest.main()
