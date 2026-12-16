"""
Candidate wordlist generation.

This module composes the transformations in transform.py into a
single generate() entry point that turns target-specific terms into a
deduplicated, policy-filtered list of password candidates.
"""

from dataclasses import dataclass, field

from common.constants import DEFAULT_MAX_CANDIDATES
from wordlist_generator.data import (
    COMMON_BASE_PASSWORDS,
    INDUSTRY_TERMS,
    MONTHS,
    SEASONS,
)
from wordlist_generator.policy import PasswordPolicy
from wordlist_generator.transform import (
    case_variants,
    leet_variant,
    with_special_chars,
    with_suffixes,
)


@dataclass
class GeneratorOptions:
    """
    Options controlling how base terms are expanded into candidates.

    Args:
        company (str | None):
            Target company/organisation name.

        industry (str | None):
            Target industry/sector, e.g. "healthcare" or "education".
            When it matches a bundled sector, related terms are added
            automatically; otherwise it is used as a plain term.

        location (str | None):
            Target office/city location.

        extra_words (list[str]):
            Additional engagement-specific terms (e.g. product names).

        years (list[str]):
            Years to append to terms, e.g. ["2025", "2026", "2027"].

        suffixes (list[str]):
            Non-year suffixes appended to terms, e.g. ["1", "123"].

        special_chars (list[str]):
            Trailing special characters appended after suffixes.

        include_case_variants (bool):
            Whether to generate lower/Capitalised/UPPER variants.

        include_leet (bool):
            Whether to generate a leetspeak variant per term.

        include_common_passwords (bool):
            Whether to include the bundled generic password list.

        include_seasons (bool):
            Whether to include season+year terms (e.g. "Summer2026").

        include_months (bool):
            Whether to include month+year terms (e.g. "January2026").

        policy (PasswordPolicy | None):
            Optional policy used to filter the final candidate set.

        exhaustive (bool):
            Generate all variants in alphabetical order rather than a
            compact, prioritized list.
    """

    company: str | None = None
    industry: str | None = None
    location: str | None = None
    extra_words: list[str] = field(default_factory=list)
    years: list[str] = field(default_factory=list)
    suffixes: list[str] = field(default_factory=list)
    special_chars: list[str] = field(default_factory=list)
    include_case_variants: bool = True
    include_leet: bool = True
    include_common_passwords: bool = True
    include_seasons: bool = False
    include_months: bool = False
    policy: PasswordPolicy | None = None
    exhaustive: bool = False


def _identity_terms(options):
    """Return the free-text terms that get the full suffix/special treatment."""

    terms = []
    for term in (options.company, options.location):
        if term:
            terms.append(term)
    if options.industry:
        terms.append(options.industry)
        terms.extend(INDUSTRY_TERMS.get(options.industry.casefold(), []))
    terms.extend(word for word in options.extra_words if word)
    if options.include_common_passwords:
        terms.extend(COMMON_BASE_PASSWORDS)
    return terms


def _seasonal_terms(options):
    """Return season/month terms, each paired with every configured year."""

    terms = []
    if options.include_seasons:
        terms.extend(SEASONS)
    if options.include_months:
        terms.extend(MONTHS)
    return terms


def _expand_term(word, *, case, leet):
    """Return the set of spelling variants (case + leetspeak) for a word."""

    variants = case_variants(word) if case else {word}
    if leet:
        variants |= {leet_variant(variant) for variant in variants}
    return variants


def _compact_candidates(options):
    """Yield candidates in a deterministic, heuristic priority order."""

    terms = [(term, False) for term in _identity_terms(options)]
    terms.extend((term, True) for term in _seasonal_terms(options))
    years = [year for year in reversed(options.years) if year]
    suffixes = [suffix for suffix in options.suffixes if suffix]
    specials = [special for special in options.special_chars if special]

    patterns = []
    for year in years:
        if specials:
            patterns.append((year, specials[0], True))
        patterns.append((year, "", True))
    for suffix in suffixes:
        if specials:
            patterns.append((suffix, specials[0], False))
        patterns.append((suffix, "", False))
    patterns.append(("", "", True))
    for special in specials[1:]:
        patterns.extend((year, special, True) for year in years)
        patterns.extend((suffix, special, False) for suffix in suffixes)
    patterns.extend(("", special, True) for special in specials)

    case_count = 4 if options.include_case_variants else 1
    variant_count = case_count * (2 if options.include_leet else 1)
    for index in range(variant_count):
        for suffix, special, include_seasonal in patterns:
            for term, seasonal in terms:
                if seasonal and not include_seasonal:
                    continue
                variants = (term, term.capitalize(), term.lower(), term.upper())
                variant = variants[index % case_count]
                if index >= case_count:
                    variant = leet_variant(variant)
                yield f"{variant}{suffix}{special}"


def generate(options):
    """
    Generate a deduplicated list of password candidates.

    Args:
        options (GeneratorOptions):
            Target terms and transformation settings.

    Returns:
        list[str]:
            Prioritized and capped by default, or sorted and uncapped
            in exhaustive mode, filtered by options.policy when supplied.
    """

    if not options.exhaustive:
        seen = set()
        candidates = []
        for candidate in _compact_candidates(options):
            if candidate in seen or (
                options.policy is not None and not options.policy.matches(candidate)
            ):
                continue
            seen.add(candidate)
            candidates.append(candidate)
            if len(candidates) == DEFAULT_MAX_CANDIDATES:
                break
        return candidates

    candidates = set()

    suffixes = list(options.suffixes) + list(options.years)

    for term in _identity_terms(options):
        for variant in _expand_term(
            term, case=options.include_case_variants, leet=options.include_leet
        ):
            for suffixed in with_suffixes(variant, suffixes):
                candidates |= with_special_chars(suffixed, options.special_chars)

    for term in _seasonal_terms(options):
        for variant in _expand_term(
            term, case=options.include_case_variants, leet=options.include_leet
        ):
            for suffixed in with_suffixes(variant, options.years):
                candidates |= with_special_chars(suffixed, options.special_chars)

    if options.policy is not None:
        candidates = {c for c in candidates if options.policy.matches(c)}

    return sorted(candidates)
