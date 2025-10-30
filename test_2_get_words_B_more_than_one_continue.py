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


    # Part 1
    # ===========

    @patch('builtins.input', side_effect=["1 2", ""])
    def test_2_get_words_B_more_than_one_continue(self,mock_input):
        print ("\ninside test_1_get_words_B_more_than_one_continue")
        with unittest.mock.patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            msg_exit = "\n\n**** DEBUGGING HINT: \n An input with a space should not be added to the list \n So make sure to use continue"
            result = hw06.get_words()
            self.assertEqual(len(result), 0, msg_exit)
            printout = mock_stdout.getvalue().strip("\n")
            expected = "Error: You provided more than one word"
            if printout == "":
                printout = "<Nothing>"
            msg = f"\n\n *** required printout must have: \n{expected}\n *** Your printout is\n{printout}"
            self.assertTrue(expected in printout, msg)

if __name__ == '__main__':
    unittest.main()