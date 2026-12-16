# Usage

All arguments are optional, but a useful wordlist needs at least one of `--company`, `--industry`, `--location`, or `--extra-words`.

```bash
wordlist-generator \
    -C Northwind \
    -I healthcare \
    -L London \
    -Y 2026 \
    -O northwind-wordlist.txt
```

## Common options

| Flag | Description |
| --- | --- |
| `-C, --company` | Target company/organisation name |
| `-I, --industry` | Target industry/sector, e.g. `healthcare`, `education`, `finance`; recognised sectors add related bundled terms |
| `-L, --location` | Target office/city location |
| `-Y, --year` | Base year (defaults to the current year); combined with `--years-back` |
| `--years-back` | Years before `--year` to include (default: 3) |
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

## Recognised industries

Passing `-I`/`--industry` with one of the following values adds bundled sector-specific terms in addition to the literal value; anything else is used as a plain freeform term:

| Industry | Bundled terms |
| --- | --- |
| `healthcare` | Hospital, Nurse, Patient, Clinic, Doctor |
| `education` | University, College, Student, School, Campus |
| `finance` | Bank, Finance, Money, Trading, Invest |
| `government` | Council, Government, Public, Service |
| `retail` | Retail, Store, Shop, Customer |
| `technology` | Tech, Software, Cloud, Data |
| `manufacturing` | Factory, Production, Industrial |

## Filtering by password policy

Pulling the real domain password policy first (for example with NetExec's `--pass-pol`) lets you discard candidates that could never satisfy it:

```bash
wordlist-generator \
    -C Northwind \
    -Y 2026 \
    --min-length 10 \
    --require-complexity \
    -O northwind-wordlist.txt
```

`--require-complexity` enforces the Active Directory default: at least three of uppercase, lowercase, digit, and special character.

## Re-running for the same target

The output is deduplicated and sorted on every run, so re-running against the same target with updated options is safe and will not accumulate duplicate entries from previous runs.

## After generating

See [Safe Password Spraying](background/safe-spraying.md) before using the generated wordlist against a live target: lockout thresholds, Fine-Grained Password Policies, and `badPwdCount` replication behaviour all affect how many candidates you can safely try per account.
