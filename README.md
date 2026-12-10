# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rior061200-stack/session-expired-one-liner/rank.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rior061200-stack/session-expired-one-liner/reward.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A program that writes a single short line to `/output/entry.txt`: the
"your session has expired, please log in again" notice, rewritten to be
as funny and as painful as possible. Entry for the
[make.fun bounty](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

## The line

> Your session expired at 2:47 a.m., one word before the end of your 3,000-word essay — don't worry, I kept the login screen exactly as you left it.

146 characters (148 bytes), one line, no trailing newline — inside the
competition gate of 1–199 characters.

## Candidates considered

Three variants were written and judged against the judge brief (comic
timing first, then originality, economy of words):

1. **Chosen (146 chars):** "Your session expired at 2:47 a.m., one word
   before the end of your 3,000-word essay — don't worry, I kept the
   login screen exactly as you left it." Concrete numbers, one object,
   punchline on the final words.
2. "Your session expired while you were typing the last line of a
   47-minute job application, so I threw away your answers and saved
   your place at the login screen." Rejected: the twist is weaker, and
   a job application is less universal than an essay at 2:47 a.m.
3. "Your session expired the second you clicked submit on a 3,000-word
   form, so your work is gone, your password is somehow wrong, and the
   timer starts again." Rejected: the three-part list dilutes the punch
   and "the timer starts again" lands soft.

## Why it works

- **One concrete scene:** 2:47 a.m., one word before the end of a
  3,000-word essay. Anyone who has lost unsaved work to a login screen
  has lived this exact minute.
- **One object:** the login screen — the thing the system did save.
- **The twist lands last:** "I kept the login screen exactly as you left
  it." The system preserved the wrong thing, and says so with fake
  reassurance ("don't worry") right before the sting.
- **No padding:** no restating of the notice, no explaining the joke.
  Every clause is either setup or punchline.
- **Small on purpose:** at 148 bytes it is also small, which matters —
  on an exact judge-rate tie, the smaller text wins.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Requires Python 3 only. No dependencies, no network.
