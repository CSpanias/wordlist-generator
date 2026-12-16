"""
Shared constants used throughout wordlist-generator.

This module contains static values and reference data that do not
change during execution, including console colours and default
transformation settings.

Constants should remain application-agnostic wherever possible and
avoid containing business logic.
"""


# ---------------------------------------------------------------------------
# Console Colours
# ---------------------------------------------------------------------------

COLOR_GREEN = "\033[0;32m"
COLOR_RED = "\033[0;31m"
COLOR_YELLOW = "\033[1;33m"
COLOR_CYAN = "\033[0;36m"
COLOR_BOLD = "\033[1m"
COLOR_RESET = "\033[0m"


# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------

# Trailing numbers/suffixes appended to base terms (company, job, location,
# custom words). Ordered roughly by real-world prevalence.
DEFAULT_SUFFIXES = ["1", "123", "!"]

# Special characters appended after a suffix is applied, e.g. "Company2026!".
DEFAULT_SPECIAL_CHARS = ["!", "1", "@"]

# How many years before/after the supplied year to generate, e.g. year=2026
# with DEFAULT_YEARS_BACK=3 and DEFAULT_YEARS_FORWARD=1 covers 2023-2027.
DEFAULT_YEARS_BACK = 3
DEFAULT_YEARS_FORWARD = 1
