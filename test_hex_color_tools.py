import unittest
from hex_color_tools import parse_hex, contrast
class T(unittest.TestCase):
    def test_parse(self): self.assertEqual(parse_hex("#1e90ff"),(30,144,255))
    def test_black_white(self): self.assertAlmostEqual(contrast((0,0,0),(255,255,255)),21.0,places=1)
if __name__=="__main__": unittest.main()
