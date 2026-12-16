"""Tests for the end-to-end candidate generation pipeline."""

import sys

from cli.main import main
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
        location="Acme",
        suffixes=["1"],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    candidates = generate(options)

    # "Acme" and "Acme1" should appear exactly once despite being
    # generated from both the company and location terms.
    assert candidates.count("Acme") == 1
    assert candidates.count("Acme1") == 1


def test_generate_industry_adds_bundled_sector_terms():
    options = GeneratorOptions(
        industry="healthcare",
        suffixes=[],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    candidates = generate(options)

    assert "healthcare" in candidates
    assert "Hospital" in candidates
    assert "Nurse" in candidates


def test_generate_unrecognised_industry_used_as_plain_term():
    options = GeneratorOptions(
        industry="Widgetmaking",
        suffixes=[],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    candidates = generate(options)

    assert candidates == ["Widgetmaking"]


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
        exhaustive=True,
    )

    candidates = generate(options)

    assert candidates == sorted(candidates)


def test_compact_is_prioritized_capped_and_filters_before_limit():
    options = GeneratorOptions(
        company="Acme",
        years=["2023", "2024", "2025", "2026"],
        suffixes=["1", "123", "!"],
        special_chars=["!", "1", "@"],
        include_seasons=True,
        include_months=True,
        policy=PasswordPolicy(min_length=8),
    )

    candidates = generate(options)

    assert len(candidates) == 50
    assert len(set(candidates)) == 50
    assert all(len(candidate) >= 8 for candidate in candidates)
    assert candidates[0] == "Acme2026!"
    assert "Summer2026!" in candidates
    assert "January2026!" in candidates
    assert candidates == generate(options)


def test_exhaustive_retains_full_sorted_expansion():
    options = GeneratorOptions(
        company="Acme",
        years=["2025", "2026"],
        suffixes=["1", "123"],
        special_chars=["!", "@"],
        include_seasons=True,
        include_months=True,
    )

    compact = generate(options)
    options.exhaustive = True
    exhaustive = generate(options)

    assert len(compact) == 50
    assert len(exhaustive) > 50
    assert set(compact).issubset(exhaustive)
    assert exhaustive == sorted(exhaustive)


def test_compact_respects_disabled_variants_and_configured_suffixes():
    options = GeneratorOptions(
        company="Acme",
        years=["2026"],
        suffixes=["123"],
        special_chars=[],
        include_case_variants=False,
        include_leet=False,
        include_common_passwords=False,
    )

    assert generate(options) == ["Acme2026", "Acme123", "Acme"]


def test_cli_compact_and_exhaustive_output(monkeypatch, tmp_path):
    output = tmp_path / "candidates.txt"
    args = [
        "wordlist-generator", "-C", "X", "-Y", "2026", "--seasons",
        "--months", "--min-length", "8", "-O", str(output),
    ]
    monkeypatch.setattr(sys, "argv", args)
    main()
    compact = output.read_text(encoding="utf-8").splitlines()

    monkeypatch.setattr(sys, "argv", [*args, "--exhaustive"])
    main()
    exhaustive = output.read_text(encoding="utf-8").splitlines()

    assert len(compact) == 50
    assert len(exhaustive) > 50
    assert set(compact).issubset(exhaustive)
