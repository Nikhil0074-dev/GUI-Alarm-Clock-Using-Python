import unittest
from src.time_utils import get_current_time_str, parse_time_str
import re

class TestAlarmClock(unittest.TestCase):
    def test_get_current_time_str(self):
        time_str = get_current_time_str()
        self.assertEqual(len(time_str), 8)
        self.assertRegex(time_str, r'\d{2}:\d{2}:\d{2}')
    
    def test_parse_time_str(self):
        self.assertEqual(parse_time_str("12:30:45"), 12*3600 + 30*60 + 45)
        self.assertIsNone(parse_time_str("invalid"))

if __name__ == '__main__':
    unittest.main()

