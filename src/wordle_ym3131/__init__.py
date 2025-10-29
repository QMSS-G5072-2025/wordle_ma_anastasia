# read version from installed package
from importlib.metadata import version
__version__ = "0.1.0"

# src/wordle_ym3131/__init__.py
from .wordle_ym3131 import (
    validate_guess,
    check_guess,
    is_valid_word,
    calculate_game_score,
)

__all__ = [
    "validate_guess",
    "check_guess",
    "is_valid_word",
    "calculate_game_score",
]

try:
    from importlib.metadata import version, PackageNotFoundError
    try:
        __version__ = version("wordle_ym3131")
    except PackageNotFoundError:
        __version__ = "0.1.0"  # fallback when running from source
except Exception:
    __version__ = "0.1.0"