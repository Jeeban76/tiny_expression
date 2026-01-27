from telang.cli import run

def test_basic_math():
    assert run("1 + 2 * 3") == 7
    assert run("(4 + 5) * 6") == 54
    assert run("10 - 3 + 2") == 9
