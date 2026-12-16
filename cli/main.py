"""
Wordlist Generator command-line interface.

This module provides the primary command-line entry point and
dispatches execution to the generate command.
"""

import argparse
from datetime import date
from importlib.metadata import version
from textwrap import dedent

from rich_argparse import RawDescriptionRichHelpFormatter

from cli.generate import run_generate
from common.constants import DEFAULT_SPECIAL_CHARS, DEFAULT_SUFFIXES, DEFAULT_YEARS_BACK, DEFAULT_YEARS_FORWARD


def main():
    """
    Execute the Wordlist Generator command-line interface.

    Command-line arguments are parsed and execution is dispatched to
    the generate command.

    Returns:
        None
    """

    class CustomFormatter(
        argparse.ArgumentDefaultsHelpFormatter,
        RawDescriptionRichHelpFormatter,
    ):
        def _get_help_string(self, action):
            if action.default is None:
                return action.help
            return super()._get_help_string(action)

    parser = argparse.ArgumentParser(
        description="Wordlist Generator",
        formatter_class=CustomFormatter,
        epilog=dedent(f"""
        Example:

            wordlist-generator generate \\
                -C Northwind \\
                -J Engineer \\
                -L London \\
                -A 020 \\
                -Y {date.today().year} \\
                -O northwind-wordlist.txt
        """),
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {version('wordlist-generator')}",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    #-----------------------------------------------
    # Generate module
    #-----------------------------------------------

    generate_parser = subparsers.add_parser(
        "generate",
        help="Generate a target-specific candidate wordlist",
        description=(
            "Generate a deduplicated, policy-filtered candidate "
            "wordlist from target-specific terms such as company "
            "name, job titles, location, and key dates."
        ),
        formatter_class=CustomFormatter,
        epilog=dedent(f"""
        Example:

            wordlist-generator generate \\
                -C Northwind \\
                -J Engineer \\
                -L London \\
                -A 020 \\
                -Y {date.today().year} \\
                -O northwind-wordlist.txt
        """),
    )

    optional_generate_parser = generate_parser.add_argument_group(
        "optional arguments"
    )

    optional_generate_parser.add_argument(
        "-C",
        "--company",
        help="Target company/organisation name",
    )

    optional_generate_parser.add_argument(
        "-J",
        "--job",
        help="Common job title at the target",
    )

    optional_generate_parser.add_argument(
        "-L",
        "--location",
        help="Target office/city location",
    )

    optional_generate_parser.add_argument(
        "-A",
        "--area-code",
        help="Local area code or postcode fragment",
    )

    optional_generate_parser.add_argument(
        "-Y",
        "--year",
        default=str(date.today().year),
        help="Base year; also generates years around it (see --years-back/--years-forward)",
    )

    optional_generate_parser.add_argument(
        "--years-back",
        type=int,
        default=DEFAULT_YEARS_BACK,
        help="Years before --year to include",
    )

    optional_generate_parser.add_argument(
        "--years-forward",
        type=int,
        default=DEFAULT_YEARS_FORWARD,
        help="Years after --year to include",
    )

    optional_generate_parser.add_argument(
        "-W",
        "--extra-words",
        help="Comma-separated engagement-specific terms, e.g. 'product1,project2'",
    )

    optional_generate_parser.add_argument(
        "--extra-words-file",
        help="File with one engagement-specific term per line",
    )

    optional_generate_parser.add_argument(
        "-S",
        "--suffixes",
        default=",".join(DEFAULT_SUFFIXES),
        help="Comma-separated suffixes appended to terms",
    )

    optional_generate_parser.add_argument(
        "-X",
        "--special-chars",
        default=",".join(DEFAULT_SPECIAL_CHARS),
        help="Comma-separated trailing special characters",
    )

    optional_generate_parser.add_argument(
        "--seasons",
        action="store_true",
        help="Include season+year terms, e.g. 'Summer2026'",
    )

    optional_generate_parser.add_argument(
        "--months",
        action="store_true",
        help="Include month+year terms, e.g. 'January2026'",
    )

    optional_generate_parser.add_argument(
        "--no-case-variants",
        action="store_true",
        help="Disable lower/Capitalised/UPPER variants",
    )

    optional_generate_parser.add_argument(
        "--no-leet",
        action="store_true",
        help="Disable leetspeak variants (e.g. Password -> P@ssw0rd)",
    )

    optional_generate_parser.add_argument(
        "--no-common-passwords",
        action="store_true",
        help="Exclude the bundled generic password list",
    )

    optional_generate_parser.add_argument(
        "--min-length",
        type=int,
        default=1,
        help="Discard candidates shorter than this",
    )

    optional_generate_parser.add_argument(
        "--max-length",
        type=int,
        default=None,
        help="Discard candidates longer than this",
    )

    optional_generate_parser.add_argument(
        "--require-complexity",
        action="store_true",
        help="Require AD-style 3-of-4 complexity (upper, lower, digit, special)",
    )

    optional_generate_parser.add_argument(
        "-O",
        "--output",
        default="wordlist.txt",
        help="Output wordlist path",
    )

    generate_parser.set_defaults(
        func=run_generate,
    )

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
