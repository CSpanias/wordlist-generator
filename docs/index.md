# Wordlist Generator

## Overview

`wordlist-generator` builds a deduplicated, policy-filtered candidate wordlist from target-specific terms, for use in authorized password assessments. It is a **wordlist generator**, not a spraying tool: it does not connect to any target or send authentication attempts. Use it to produce the candidate list you feed into your own spraying tool (e.g. a Kerberos/LDAP/SMB spraying tool or `conpass`).

## Why not just use a generic list?

Generic breach-derived wordlists rarely reflect how a specific organisation actually builds passwords. Real-world passwords are frequently derived from:

* the company name and common suffixes (`Acme1`, `Acme123!`)
* the office location
* the target's industry/sector (e.g. `Hospital`, `University`)
* the current year, and a handful of years before it
* seasonal/monthly rotation patterns (`Summer2026`, `January2026`)
* leetspeak substitutions of the above (`@cme2026!`)

`wordlist-generator` expands a small set of target-specific terms into these realistic variants, then filters the result against the target's actual password policy so you are not submitting attempts that could never succeed.

## Key Features

* Target-specific term expansion: company, industry/sector (with bundled sector terms), location, and arbitrary extra words
* Case variants (lower/Capitalised/UPPER) and single-pass leetspeak substitutions
* Configurable suffixes, special characters, and a configurable range of years up to a base year
* Optional seasonal/monthly terms
* A bundled, small set of generic passwords seen across most engagements
* Password policy filtering (minimum/maximum length, AD-style 3-of-4 complexity)
* Up to 50 prioritized candidates by default, with an `--exhaustive` option for the full sorted list
* Deduplicated output, overwritten on each run

The default limit is not a safe attempt count. Review and select candidates based on the engagement's rules and applicable lockout policies.

## Licence

Wordlist Generator is licensed under the [MIT License](https://github.com/CSpanias/wordlist-generator/blob/main/LICENSE).
