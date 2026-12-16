"""Tests for the end-to-end candidate generation pipeline."""

from wordlist_generator.generator import GeneratorOptions, generate
from wordlist_generator.policy import PasswordPolicy


def test_generate_combines_company_with_suffixes_and_specials():
    options = GeneratorOptions(
        company="Acme",
        suffixes=["1"],
        special_chars=["!"],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    candidates = generate(options)

    assert "Acme" in candidates
    assert "Acme1" in candidates
    assert "Acme1!" in candidates
    assert "Acme!" in candidates


def test_generate_deduplicates_candidates():
    options = GeneratorOptions(
        company="Acme",
        job="Acme",
        suffixes=["1"],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    candidates = generate(options)

    # "Acme" and "Acme1" should appear exactly once despite being
    # generated from both the company and job terms.
    assert candidates.count("Acme") == 1
    assert candidates.count("Acme1") == 1


def test_generate_applies_policy_filter():
    options = GeneratorOptions(
        company="Acme",
        suffixes=["1", "123"],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
        policy=PasswordPolicy(min_length=7),
    )

    candidates = generate(options)

    assert all(len(candidate) >= 7 for candidate in candidates)
    assert "Acme1" not in candidates
    assert "Acme123" in candidates


def test_generate_includes_seasons_with_years():
    options = GeneratorOptions(
        years=["2026"],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
        include_seasons=True,
    )

    candidates = generate(options)

    assert "Summer2026" in candidates
    assert "Winter2026" in candidates


def test_generate_returns_sorted_list():
    options = GeneratorOptions(
        company="Acme",
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    candidates = generate(options)

    assert candidates == sorted(candidates)
