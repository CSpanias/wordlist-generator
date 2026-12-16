"""Tests for password policy filtering."""

from wordlist_generator.policy import PasswordPolicy


def test_min_length_rejects_shorter_candidates():
    policy = PasswordPolicy(min_length=8)

    assert policy.matches("Acme123!") is True
    assert policy.matches("Acme1!") is False


def test_max_length_rejects_longer_candidates():
    policy = PasswordPolicy(max_length=10)

    assert policy.matches("Acme123!") is True
    assert policy.matches("AcmeCorporation2026!") is False


def test_require_complexity_needs_three_of_four_categories():
    policy = PasswordPolicy(require_complexity=True)

    # Upper, lower, digit -> 3 categories, satisfies the requirement.
    assert policy.matches("Acme123") is True
    # Lowercase only -> 1 category, fails the requirement.
    assert policy.matches("acme") is False


def test_complexity_disabled_by_default():
    policy = PasswordPolicy()

    assert policy.matches("acme") is True
