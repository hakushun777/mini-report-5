"""Small calculation helpers: FizzBuzz, leap years and grades."""


def fizzbuzz(n):
    """Return "Fizz", "Buzz" or "FizzBuzz" for multiples of 3, 5 or both, else n as a string."""
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def is_leap_year(year):
    """Return True if year is a leap year in the Gregorian calendar."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def grade(score):
    """Convert a score to a grade: "A" for 80 or more, "B" for 60 or more, otherwise "C".

    Raises ValueError if score is not between 0 and 100.
    """
    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100")
    if score >= 80:
        return "A"
    if score >= 60:
        return "B"
    return "C"
