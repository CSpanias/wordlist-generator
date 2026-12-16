# Wordlist-Generator

## Overview

`wordlist-generator` is a target-specific candidate wordlist generator for authorized password assessments. It expands a small set of target terms (company, industry/sector, location, dates, etc.) into realistic, deduplicated password candidates and can filter them against a real password policy.

It is a wordlist generator, not a spraying tool: it does not connect to any target or send authentication attempts.

📖 **Documentation:** https://cspanias.github.io/wordlist-generator/

## Key Features

* Target-specific term expansion: company, industry/sector (with bundled sector terms), location, and arbitrary extra words
* Case variants (lower/Capitalised/UPPER) and single-pass leetspeak substitutions
* Configurable suffixes, special characters, and a configurable range of years up to a base year
* Optional seasonal/monthly terms
* A bundled, small set of generic passwords seen across most engagements
* Password policy filtering (minimum/maximum length, AD-style 3-of-4 complexity)
* Up to 50 prioritized candidates by default, with an `--exhaustive` option for the full sorted list
* Deduplicated output, overwritten on each run

## Installation

### UV (Recommended)

> Recommended for most users who simply want to use the tool.

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install wordlist-generator
uv tool install git+https://github.com/CSpanias/wordlist-generator

# Verify installation
wordlist-generator -h

# Update
uv tool upgrade wordlist-generator
```

### Development Installation

> Recommended for contributors and anyone modifying the source code.
>
> The editable installation (`-e`) allows local code changes to take effect immediately without reinstalling the package.

```bash
# Clone repository
git clone https://github.com/CSpanias/wordlist-generator
cd wordlist-generator

# Create virtual environment
uv venv

# Install editable package
uv pip install -e .

# Verify installation
wordlist-generator -h

# Install test dependencies and run the test suite
uv pip install "pytest>=9,<10"
python -m pytest tests
```

## Quick Start

```bash
wordlist-generator \
    -C Northwind \
    -I healthcare \
    -L London \
    -Y 2026 \
    --seasons \
    --min-length 10 \
    --require-complexity \
    -O northwind-wordlist.txt
```

Before using the generated wordlist against a live target, read [Safe Password Spraying](docs/background/safe-spraying.md): lockout thresholds, Fine-Grained Password Policies, and `badPwdCount` replication behaviour all affect how many candidates you can safely try per account.
The 50-candidate limit is not a safe attempt count. Review and select candidates according to the engagement's rules and applicable lockout policies.

For full option documentation, see:

📖 https://cspanias.github.io/wordlist-generator/

## Licence

Wordlist Generator is licensed under the [MIT License](LICENSE).
