"""
Generate command implementation.

Translates parsed command-line arguments into a GeneratorOptions
instance, runs generation, applies the optional policy filter, and
writes the resulting wordlist to disk.
"""

from pathlib import Path

from common.console import info, ok, summary, warn
from wordlist_generator.generator import GeneratorOptions, generate
from wordlist_generator.policy import PasswordPolicy


def _split_csv(value):
    """Split a comma-separated CLI value into a clean list of terms."""

    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def _load_words_file(path):
    """Read one term per line from a file, ignoring blanks and comments."""

    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def _year_range(year, years_back, years_forward):
    """Return the configured year plus years_back/years_forward around it."""

    base = int(year)
    return [str(base + offset) for offset in range(-years_back, years_forward + 1)]


def run_generate(args):
    """
    Execute the generate command.

    Args:
        args (argparse.Namespace):
            Parsed command-line arguments.

    Returns:
        None
    """

    extra_words = _split_csv(args.extra_words)
    if args.extra_words_file:
        extra_words.extend(_load_words_file(args.extra_words_file))

    years = _year_range(args.year, args.years_back, args.years_forward) if args.year else []

    policy = None
    if args.min_length > 1 or args.max_length is not None or args.require_complexity:
        policy = PasswordPolicy(
            min_length=args.min_length,
            max_length=args.max_length,
            require_complexity=args.require_complexity,
        )

    options = GeneratorOptions(
        company=args.company,
        job=args.job,
        location=args.location,
        area_code=args.area_code,
        extra_words=extra_words,
        years=years,
        suffixes=_split_csv(args.suffixes),
        special_chars=_split_csv(args.special_chars),
        include_case_variants=not args.no_case_variants,
        include_leet=not args.no_leet,
        include_common_passwords=not args.no_common_passwords,
        include_seasons=args.seasons,
        include_months=args.months,
        policy=policy,
    )

    info("Generating wordlist...")
    candidates = generate(options)

    if not candidates:
        warn("No candidates matched the supplied options and policy; nothing written.")
        return

    output_path = Path(args.output)
    output_path.write_text("\n".join(candidates) + "\n", encoding="utf-8")

    ok(f"{output_path} generated")
    summary("Candidates", len(candidates))
    if policy is not None:
        summary("Policy filter", "min length, complexity" if policy.require_complexity else "min length")
