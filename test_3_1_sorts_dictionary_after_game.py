import pytest
import engine_module
from unittest.mock import patch

# TTT_high_scores_ORIGINAL.txt contents
# Mar, 7
# Yak, 2
# Pablo, 1
# Computer,-10

player_info = [("Pablo", ["Pablo", 1]), ("Yak", ["Yak", 2])]
high_scores = {}
high_scores["Mar"] = 7
high_scores["Yak"] = 2
high_scores["Pablo"] = 1
high_scores["Computer"] = -10
# Part 1
# ===========
def test_3_1_sorts_dictionary_after_game(capsys, monkeypatch):
    with patch('builtins.input', side_effect=["Pablo", "Yak", "5", "2", "1","8", "9","2", "4"]) as mock_input:
        result = engine_module.run_game_loop(1, player_info, high_scores)
    captured = capsys.readouterr()

    sorted_list = list(result.items())
    first = sorted_list[0][0]  # Mar has 7
    second = sorted_list[1][0] # Pablo should now have 2
    third = sorted_list[2][0] # Yak should now have 1
    fourth = sorted_list[3][0] # Computer has -10

    hint1 = "\n\n *** If we start from the scores shown on \"TTT_high_scores_ORIGINAL.txt\"\n"
    hint2 = "\t If we run a Pablo Vs Yak game where pablo wins, \n"
    hint3 = "\t The run_game_loop function should return a dictionary\n"
    hint4 = "\t With the following order:\n"
    hint5 = "\t {\"Mar\": 7, \"Pablo\": 2, \"Yak\": 1, \"Computer]\": -10}\n"
    hint6 = f"Your returned dictionary is: \n"
    hint7 = f"\t {result}\n"
    long_hint = hint1+hint2+hint3+hint4+hint5+hint6+hint7

    assert  first == "Mar" and second == "Pablo" and third == "Yak" and fourth == "Computer", long_hint
