import unittest
from evaluate import wilson

class WilsonTests(unittest.TestCase):
    def test_small_vs_large(self):
        self.assertAlmostEqual(wilson(2,0)[0],.3424,places=3)
        self.assertAlmostEqual(wilson(200,0)[0],.9812,places=3)
    def test_empty(self):
        self.assertIsNone(wilson(0,0))
    def test_bounds(self):
        self.assertAlmostEqual(wilson(0,5)[0],0)
        self.assertAlmostEqual(wilson(5,0)[1],1)
    def test_width(self):
        a,b=wilson(8,2),wilson(80,20)
        self.assertGreater(a[1]-a[0],b[1]-b[0])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            wilson(-1,2)

if __name__ == "__main__":
    unittest.main()
