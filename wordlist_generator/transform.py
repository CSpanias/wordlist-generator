"""
Word-level transformations used to expand a base term into realistic
password candidates.

Each function returns a set so callers can compose transformations
without worrying about duplicate candidates creeping in.
"""

from wordlist_generator.data import LEET_SUBSTITUTIONS


def case_variants(word):
    """
    Return common capitalisation variants of a word.

    Args:
        word (str):
            Base word to transform.

    Returns:
        set[str]:
            The original word, lowercase, capitalised, and uppercase
            variants.
    """

    return {word, word.lower(), word.capitalize(), word.upper()}


def leet_variant(word):
    """
    Return a single leetspeak substitution pass over a word.

    Only one substitution pass is applied (not every combination of
    substituted/unsubstituted characters) to keep candidates realistic
    and the output size manageable.

    Args:
        word (str):
            Base word to transform.

    Returns:
        str:
            The word with each matched lowercase character replaced
            per LEET_SUBSTITUTIONS. Casing of unmatched characters is
            preserved.
    """

    return "".join(
        LEET_SUBSTITUTIONS.get(char.lower(), char) for char in word
    )


def with_suffixes(word, suffixes):
    """
    Return a word combined with each supplied suffix, plus the bare word.

    Args:
        word (str):
            Base word to transform.

        suffixes (Iterable[str]):
            Suffixes to append, e.g. years, area codes, or digit
            sequences such as "123".

    Returns:
        set[str]:
            The bare word and word+suffix for every suffix.
    """

    candidates = {word}
    for suffix in suffixes:
        if suffix:
            candidates.add(f"{word}{suffix}")
    return candidates


def with_special_chars(word, special_chars):
    """
    Return a word combined with each supplied trailing special character.

    Args:
        word (str):
            Base word to transform.

        special_chars (Iterable[str]):
            Special characters appended to the word, e.g. "!" or "@".

    Returns:
        set[str]:
            The bare word and word+special for every special character.
    """

    candidates = {word}
    for special in special_chars:
        if special:
            candidates.add(f"{word}{special}")
    return candidates
