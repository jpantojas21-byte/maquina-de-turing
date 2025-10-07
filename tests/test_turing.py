
import pytest
from turing import TuringMachine, load_config

cfg = load_config("tm_0n1n_strict.json")

@pytest.mark.parametrize("input_str,expected", [
    ("", "accept"),
    ("01", "accept"),
    ("0011", "accept"),
    ("001", "reject"),
    ("1100", "reject"),
    ("0101", "reject"),
    ("000111", "accept"),
    ("0", "reject"),
    ("1", "reject"),
])
def test_cases(input_str, expected):
    tm = TuringMachine(cfg)
    tm.reset(input_str)
    result, _ = tm.run(max_steps=1000)
    assert result == expected
