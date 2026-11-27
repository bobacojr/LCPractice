import unittest

def counts(numbers):
    dict = {}
    
    for i in numbers:
        dict[i] = dict.get(i, 0) + 1
    return dict

class Fluency(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(counts([1, 1, 2]), {1: 2, 2: 1})

if __name__ == "__main__":
    unittest.main()