import pytest

from calc.core import fizzbuzz, grade, is_leap_year


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, "1"),
        (3, "Fizz"),
        (5, "Buzz"),
        (15, "FizzBuzz"),
        (6, "Fizz"),
        (10, "Buzz"),
        (30, "FizzBuzz"),
        (7, "7"),
    ],
)
def test_fizzbuzz(n, expected):
    assert fizzbuzz(n) == expected


@pytest.mark.parametrize(
    "year, expected",
    [
        (2000, True),
        (1900, False),
        (2024, True),
        (2023, False),
        (2100, False),
    ],
)
def test_is_leap_year(year, expected):
    assert is_leap_year(year) is expected


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (80, "A"),
        (79, "B"),
        (60, "B"),
        (59, "C"),
        (0, "C"),
    ],
)
def test_grade(score, expected):
    assert grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_grade_out_of_range(score):
    with pytest.raises(ValueError, match="^score must be between 0 and 100$"):
        grade(score)
