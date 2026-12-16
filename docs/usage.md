# Usage

`wordlist-generator` has a single `generate` command. All arguments are optional, but a useful wordlist needs at least one of `--company`, `--job`, `--location`, or `--extra-words`.

```bash
wordlist-generator generate \
    -C Northwind \
    -J Engineer \
    -L London \
    -A 020 \
    -Y 2026 \
    -O northwind-wordlist.txt
```

## Common options

| Flag | Description |
| --- | --- |
| `-C, --company` | Target company/organisation name |
| `-J, --job` | Common job title at the target |
| `-L, --location` | Target office/city location |
| `-A, --area-code` | Local area code or postcode fragment |
| `-Y, --year` | Base year (defaults to the current year); combined with `--years-back`/`--years-forward` |
| `-W, --extra-words` | Comma-separated engagement-specific terms |
| `--extra-words-file` | File with one engagement-specific term per line |
| `-S, --suffixes` | Comma-separated suffixes appended to terms (default: `1,123,!`) |
| `-X, --special-chars` | Comma-separated trailing special characters (default: `!,1,@`) |
| `--seasons` | Include season+year terms, e.g. `Summer2026` |
| `--months` | Include month+year terms, e.g. `January2026` |
| `--no-case-variants` | Disable lower/Capitalised/UPPER variants |
| `--no-leet` | Disable leetspeak variants |
| `--no-common-passwords` | Exclude the bundled generic password list |
| `-O, --output` | Output wordlist path (default: `wordlist.txt`) |

## Filtering by password policy

Pulling the real domain password policy first (for example with NetExec's `--pass-pol`) lets you discard candidates that could never satisfy it:

```bash
wordlist-generator generate \
    -C Northwind \
    -Y 2026 \
    --min-length 10 \
    --require-complexity \
    -O northwind-wordlist.txt
```

`--require-complexity` enforces the Active Directory default: at least three of uppercase, lowercase, digit, and special character.

## Re-running for the same target

The output is deduplicated and sorted on every run, so re-running `generate` against the same target with updated options is safe and will not accumulate duplicate entries from previous runs.

## After generating

See [Safe Password Spraying](background/safe-spraying.md) before using the generated wordlist against a live target: lockout thresholds, Fine-Grained Password Policies, and `badPwdCount` replication behaviour all affect how many candidates you can safely try per account.
