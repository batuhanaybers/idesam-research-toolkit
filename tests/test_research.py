import unittest
from research import sample_size, frequencies, cross_tab
class Tests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(sample_size(),385)
        self.assertEqual(sample_size(1000),278)
    def test_frequency(self):
        self.assertEqual(frequencies(['a','a','b','',None])[0]['count'],2)
        self.assertEqual(frequencies([]),[])
    def test_cross(self):
        self.assertEqual(cross_tab([{'a':'x','b':'y'}],'a','b')[('x','y')],1)
    def test_invalid(self):
        with self.assertRaises(ValueError): sample_size(margin=0)
