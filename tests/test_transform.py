"""Tests for word-level transformations."""

from wordlist_generator.transform import (
    case_variants,
    leet_variant,
    with_special_chars,
    with_suffixes,
)


def test_case_variants_includes_lower_capitalised_and_upper():
    variants = case_variants("northWIND")

    assert "northWIND" in variants
    assert "northwind" in variants
    assert "Northwind" in variants
    assert "NORTHWIND" in variants


def test_leet_variant_substitutes_matched_characters_case_insensitively():
    assert leet_variant("Password") == "P@$$w0rd"
    assert leet_variant("ACME") == "@CM3"


def test_leet_variant_leaves_unmatched_characters_untouched():
    assert leet_variant("xyz") == "xyz"


def test_with_suffixes_includes_bare_word_and_each_suffix():
    result = with_suffixes("Acme", ["1", "123"])

    assert result == {"Acme", "Acme1", "Acme123"}


def test_with_suffixes_ignores_empty_suffixes():
    result = with_suffixes("Acme", ["", "1"])

    assert result == {"Acme", "Acme1"}


def test_with_special_chars_includes_bare_word_and_each_special():
    result = with_special_chars("Acme1", ["!", "@"])

    assert result == {"Acme1", "Acme1!", "Acme1@"}
