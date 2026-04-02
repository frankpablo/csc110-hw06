import pytest
import fileio_module
from unittest.mock import patch

# TTT_high_scores_ORIGINAL.txt contents
# Mar, 7
# Yak, 2
# Pablo, 1
# Computer,-10

player_info = [("PlayerA", ["PlayerA", 4]), ("PlayerB", ["PlayerB", 3])]
high_scores = {}
high_scores["PlayerA"] = 4
# high_scores["PlayerB"] = 3
# high_scores["PlayerC"] = 2
# high_scores["PlayerD"] = 1


# Part 1
# ===========
def test_2_1_writes_data_into_dictionary(capsys, monkeypatch):
    fileio_module.write_high_scores("TTT_high_scores_TESTING.txt", high_scores)
    result = fileio_module.read_high_scores("TTT_high_scores_TESTING.txt")
    captured = capsys.readouterr()

    A_out = result.get("PlayerA", "missing")
    B_out = result.get("PlayerB", "missing")
    C_out = result.get("PlayerC", "missing")
    D_out = result.get("PlayerD", "missing")

    expected_A = "key:\"PlayerA\", value:4"
    expected_B = "key:\"PlayerB\", value:3"
    expected_C = "key:\"PlayerC\", value:2"
    expected_D = "key:\"PlayerD\", value:1"

    hint1 = f"\n\n *** the file created with the write_high_scores function\n"
    hint2 = f"\tshould be called \"TTT_high_scores_TESTING.txt\"\n"
    hint3 = f"\t and should have these contents: \n"
    hint4 = "PlayerA, 4\nPlayerB, 3\nPlayerC, 2\n,PlayerD, 1\n"
    long_hint = hint1+hint2+hint3+hint4
    assert  A_out != "missing" and A_out == 4, long_hint+"\n PlayerA not correct"
    assert  B_out != "missing" and B_out == 3, long_hint+"\n PlayerB not correct"
    assert  C_out != "missing" and C_out == 2, long_hint+"\n PlayerC not correct"
    assert  D_out != "missing" and D_out == 1, long_hint+"\n PlayerD not correct"
