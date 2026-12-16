# Safe Password Spraying

`wordlist-generator` only produces candidate passwords; it does not perform or pace any authentication attempts. Before using its output against a live Active Directory environment, understand how AD processes failed logons so you do not lock accounts out. This page summarises the key mechanics; see [Sources](#sources) for the full technical detail.

## Account lockout policy

The relevant settings live in the `Account Lockout Policy` of the effective domain password policy (the `Default Domain Policy` GPO, unless overridden):

* **Lockout threshold** – the number of failed attempts before an account locks.
* **Observation window** (reset account lockout timer) – how long without a failure before the failed-attempt counter resets to zero.
* **Lockout duration** – how long a locked account stays locked before auto-unlocking.

Any standard domain user can read this policy, for example with NetExec's `--pass-pol`. A conservative spraying cadence stays at least one attempt below the threshold within each observation window, leaving room for a legitimate failed login by the real user.

## Fine-Grained Password Policies (FGPPs) can override this

Specific users or groups can have a stricter policy applied via a Password Settings Object (PSO), which standard users cannot read directly. Two world-readable attributes reveal whether a PSO applies without revealing its settings:

* `msDS-PSOApplied`
* `msDS-ResultantPSO`

If either attribute is present on an account, treat its effective lockout threshold as unknown and exclude it from the spray rather than risk locking it out.

## `badPwdCount` is per-domain-controller, not global

`badPwdCount` is a non-replicated attribute: each domain controller tracks it independently for the same user. The PDC Emulator FSMO role aggregates failed attempts observed elsewhere via `NetrLogonSamLogonEx`/`NetrLogonSendToSam`, but it is not simply "the" authoritative value. In practice, this means spraying against a single DC does not reliably bypass the lockout threshold, and tools that query every DC and track the highest observed count (such as `conpass`) behave more safely than tools that only check one.

## The n-2 rule

If an attempted password matches either of a user's two most recent historical passwords, authentication fails but `badPwdCount` is **not** incremented. This exists so a user who tries their just-changed-from password shortly after a reset is not punished for it. It is a reminder that failed-attempt counts do not map 1:1 onto "incorrect password" guesses from an attacker's wordlist either.

## Practical takeaways for this tool's output

* Always retrieve the real lockout policy (and check for PSOs) before spraying; do not assume the default.
* Prefer `--min-length`/`--require-complexity` to drop candidates that cannot satisfy the policy, reducing wasted and potentially risky attempts.
* Keep each spraying round small and spaced according to the observation window, regardless of how large the generated wordlist is.
* Exclude accounts flagged with `msDS-PSOApplied`/`msDS-ResultantPSO` from automated runs unless their specific policy is known.

## Sources

* Mollysec, [Password Spraying Explained: Policies, Lockouts, and badPwdCount](https://mollysec.com/posts/password-spray/)
* hackndo, [Password spraying and account lockout](https://en.hackndo.com/password-spraying-lockout/)
* [`conpass`](https://github.com/login-securite/conpass) - password spraying tool with multi-DC `badPwdCount` awareness
* [NetExec](https://www.netexec.wiki/smb-protocol/enumeration/enumerate-domain-password-policy-1) - `--pass-pol` domain password policy enumeration
* Richard Mueller, [Bad Password Count and Account Lockout](https://rlmueller.net/BadPwdAcctLockout.htm) - origin of the n-2 rule
* Microsoft, [`badPwdCount` attribute](https://learn.microsoft.com/en-us/windows/win32/adschema/a-badpwdcount)
* Microsoft, [Fine-Grained Password Policies](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies?tabs=adac)
