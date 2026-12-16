"""
Bundled reference data used to seed generated wordlists.

Keeping this data separate from the generation logic makes it easy to
review, extend, or swap out without touching the transformation code.
"""

# Common seasonal/month terms used in corporate password rotation
# policies (e.g. "Summer2026", "January2026").
SEASONS = ["Spring", "Summer", "Autumn", "Fall", "Winter"]

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

# Leetspeak substitutions applied as a single pass over a word, e.g.
# "Password" -> "P@ssw0rd". Kept intentionally small: stacking many
# substitutions produces unrealistic candidates that rarely match real
# user behaviour.
LEET_SUBSTITUTIONS = {
    "a": "@",
    "o": "0",
    "s": "$",
    "i": "1",
    "e": "3",
}

# Small bundled set of generic passwords that show up in almost every
# password-spray engagement, independent of the target organisation.
# Extend with --extra-words/--extra-words-file for engagement-specific
# terms rather than editing this list.
COMMON_BASE_PASSWORDS = [
    "Password",
    "Welcome",
    "Changeme",
    "Letmein",
    "Qwerty",
    "Admin",
    "Summer",
    "Winter",
]
