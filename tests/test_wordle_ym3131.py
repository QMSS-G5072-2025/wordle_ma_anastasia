
import pytest
from wordle_ym3131 import validate_guess, check_guess, is_valid_word

"""
Test file for Wordle functions

"""

# Word list for testing
WORD_LIST = [
    "crane", "apple", "hello", "world", "python",
    "house", "water", "light", "music", "dream",
    "happy", "smile", "peace", "heart", "brain",
    "table", "chair", "phone", "paper", "green"
]


# =============================================================================
# PART 1: BASIC TESTING
# =============================================================================
# Note: Each test function can contain multiple related assertions.
# This is standard practice - you're testing the same function with different
# inputs to verify it handles various scenarios correctly.

def test_validate_guess():
    """
    Validate that guesses meet length/alphabetic/lowercase rules.
    Adjust if your function raises instead of returning False.
    """
    # valid 5-letter lowercase
    assert validate_guess("crane") is True

    # uppercase not allowed
    assert validate_guess("CrAnE") is False

    # non-alphabetic not allowed
    assert validate_guess("cr4ne") is False
    assert validate_guess("cr-ne") is False

    # wrong length
    assert validate_guess("cat") is False       # too short
    assert validate_guess("bananas") is False   # too long

    # edge cases
    assert validate_guess("") is False

def test_check_guess_basic():
    expected = [
        ('r', 'yellow'), ('e', 'yellow'), ('a', 'green'),
        ('c', 'yellow'), ('t', 'gray')
    ]
    assert check_guess("crane", "react") == expected

    # perfect match -> all green
    result_perfect = check_guess("crane", "crane")
    assert all(color == "green" for _, color in result_perfect)

    # no matches -> all gray
    result_none = check_guess("xxxxx", "crane")
    assert all(color == "gray" for _, color in result_none)

    # duplicates — structural sanity
    res_dup = check_guess("apple", "paper")
    assert isinstance(res_dup, list) and len(res_dup) == 5
    assert all(c in {"green", "yellow", "gray"} for _, c in res_dup)

    # Edge cases: different lengths
    short = check_guess("cat", "crane")
    long = check_guess("bananas", "crane")
    assert isinstance(short, list)
    assert isinstance(long, list)

def test_is_valid_word():
    """
    Test the validity against the word list
     """
    # valid words (case-insensitive expected)
    assert is_valid_word("apple", WORD_LIST) is True
    assert is_valid_word("APPLE", WORD_LIST) is True

    # not in list
    assert is_valid_word("qwert", WORD_LIST) is False

    # edge: empty
    assert is_valid_word("", WORD_LIST) is False


# =============================================================================
# PART 2: ADVANCED TESTING
# =============================================================================
@pytest.mark.parametrize("secret_word,guess,expected", [
    # Perfect match (all green)
    ("crane", "crane",
     [('c','green'), ('r','green'), ('a','green'), ('n','green'), ('e','green')]),

    # No matches (all gray)
    ("crane", "xxxxx",
     [('x','gray'), ('x','gray'), ('x','gray'), ('x','gray'), ('x','gray')]),

    # Duplicate letters in guess
    ("paper", "apple",
     [('a', 'yellow'), ('p', 'yellow'), ('p', 'green'), ('l', 'gray'), ('e', 'yellow')]),

    # Mixed results
    ("hello", "lemon",
     [('l', 'yellow'), ('e', 'green'), ('m', 'gray'), ('o', 'yellow'), ('n', 'gray')]),

    # Many shared letters wrong order
    ("house", "shout",
     [('s', 'yellow'), ('h', 'yellow'), ('o', 'yellow'), ('u', 'yellow'), ('t', 'gray')]),
])

def test_check_guess_comprehensive(secret_word, guess, expected):
    """
        Test check_guess with multiple scenarios using parametrize.
        """
    result = check_guess(secret_word, guess)
    assert result == expected, f"Failed for {secret_word} vs {guess}. Expected {expected}, got {result}"

@pytest.fixture
def common_word_list():
    """
    Provide a reusable word list for tests.
    """
    return WORD_LIST.copy()

def test_word_list_fixture(common_word_list):
    """
    Demonstrate using the fixture with is_valid_word.
    """
    assert is_valid_word("green", common_word_list) is True
    assert is_valid_word("gReEn", common_word_list) is True
    assert is_valid_word("zzzzz", common_word_list) is False
