import unittest
import sys, io
import hw06
from unittest.mock import patch

stdout = sys.stdout
stdin = sys.stdin
student_code = ""

# Define a custom exception to ensure it's not raised elsewhere
class EndError(Exception):
    pass

class CS110_hw06_UnitTests(unittest.TestCase):
    def setUp(self):
        global stdout
        global stdin
        stdout = sys.stdout
        stdin = sys.stdin

    def tearDown(self):
        global stdout
        global stdin
        sys.stdin = stdin
        sys.stdout = stdout

    input1 = ['this', 'is', 'a', 'simple', 'test']
    expected1 =  ['this', 'is', 'a', 'simple', 'test']



    input2 = ['one', 'one', 'two', 'two', 'three', 'three']
    expected2 = [[], [], ['one', 'two'], [], ['three'], [], [], [] ]

    input3 = ["first", "second", "third", "one", "two", "three",
            "a", "word", "of", "short", "length", "in", "here",
            "small", "is", "longer", "than", "big",
            "observe", "has", "seven", "letters",
            "eight", "is", "the", "absolute", "maximum",
             "in", "this", "language"]
    expected3 = [['a'],['in', 'is', 'of'],['big', 'has', 'one', 'the', 'two'],['here', 'than', 'this', 'word'],['eight', 'first', 'seven', 'short', 'small', 'third', 'three'],['length', 'longer', 'second'],['letters', 'maximum', 'observe'],['absolute', 'language']]

    input4 = ["a","is","the","first","letter","and","a","good","one","at","that","and","makes","the","language","an","absolute","joy"]
    expected4 = [['a'], ['an', 'at', 'is'], ['and', 'joy', 'one', 'the'], ['good', 'that'], ['first', 'makes'], ['letter'], [], ['absolute', 'language']]



    # Part 2
    # ===========

    def test_7_get_structured_list_G_repeated_words(self):
        print ("\ninside test_2_get_structured_list_G_repeated_words")
        result = hw06.get_structured_list(self.input2)
        expected = self.expected2
        self.assertEqual(
            expected, result,
            f"\n\n *** required values after call: \n{expected}\n *** Your actual values: \n{result}"
        )


if __name__ == '__main__':
    unittest.main()