import unittest
from app_mod import find_async_global_writes
class T(unittest.TestCase):
    def test_async(self):
        self.assertEqual(find_async_global_writes('async def run():\n    global counter\n    counter += 1'), ['counter'])
if __name__ == '__main__': unittest.main()
