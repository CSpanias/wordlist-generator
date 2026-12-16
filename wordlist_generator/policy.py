"""
Password policy modelling and filtering.

Generated candidates are only useful if they could plausibly satisfy
the target's password policy. This module filters a candidate set
against a minimum/maximum length and, optionally, Active Directory
style complexity (at least three of: uppercase, lowercase, digit,
special character).
"""

import string
from dataclasses import dataclass


@dataclass(frozen=True)
class PasswordPolicy:
    """
    Password policy constraints used to filter generated candidates.

    Args:
        min_length (int):
            Minimum acceptable password length.

        max_length (int | None):
            Maximum acceptable password length, or None for no limit.

        require_complexity (bool):
            When True, require at least three of the four Active
            Directory default complexity categories (uppercase,
            lowercase, digit, special character).
    """

    min_length: int = 1
    max_length: int | None = None
    require_complexity: bool = False

    def matches(self, password):
        """
        Determine whether a candidate password satisfies this policy.

        Args:
            password (str):
                Candidate password to evaluate.

        Returns:
            bool:
                True if the password satisfies the configured length
                and complexity constraints.
        """

        length = len(password)
        if length < self.min_length:
            return False
        if self.max_length is not None and length > self.max_length:
            return False
        if self.require_complexity and not _meets_complexity(password):
            return False
        return True


def _meets_complexity(password):
    """Return True when password satisfies AD-style 3-of-4 complexity."""

    categories_met = sum(
        [
            any(c.islower() for c in password),
            any(c.isupper() for c in password),
            any(c.isdigit() for c in password),
            any(c in string.punctuation for c in password),
        ]
    )
    return categories_met >= 3
