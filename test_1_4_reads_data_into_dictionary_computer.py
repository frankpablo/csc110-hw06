import pytest
import fileio_module
from unittest.mock import patch

# TTT_high_scores_ORIGINAL.txt contents
# Mar, 7
# Yak, 2
# Pablo, 1
# Computer,-10



# Part 1
# ===========
def test_1_4_reads_data_into_dictionary_computer(capsys, monkeypatch):
    result = fileio_module.read_high_scores("TTT_high_scores_ORIGINAL.txt")
    captured = capsys.readouterr()

    mar_out = result.get("Mar", "missing")
    yak_out = result.get("Yak", "missing")
    pablo_out = result.get("Pablo", "missing")
    computer_out = result.get("Computer", "missing")

    expected_mar = "key:\"Mar\", value:7"
    expected_yak = "key:\"Yak\", value:2"
    expected_pablo = "key:\"Pablo\", value:1"
    expected_computer = "key:\"Mar\", value:-10"

    hint1 = f"\n\n *** the dictionary returned from the read_high_scores function\n"
    hint2 = f"\twhen it's called with the argument \"TTT_high_scores_ORIGINAL.txt\"\n"
    hint3 = f"\t should include the key:value pair: \n{expected_computer}\n"
    long_hint = hint1+hint2+hint3
    assert  computer_out != "missing" and computer_out == -10, long_hint
