"""Hidden tests: test_ functions with plain asserts, no pytest fixtures.
The flow imports the model's module under the name in task.json; files
.py and .json beside this one are copied along (data, a large input)."""
from solution import solve


def test_the_example_from_the_specification():
    assert solve("…") == […]


def test_empty_input():
    assert solve("") == []


# A message after an assert is what a fix round reads; say what was
# expected, e.g.: assert got == want, f"for {inp!r}: {got!r}, expected {want!r}"
