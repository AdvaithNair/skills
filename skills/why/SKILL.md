---
name: why
description: "Trace git log, blame, and PR records to explain why code is shaped a certain way, where a threshold came from, or how a regression entered."
---

# Why

Answer from the historical record, not by guessing from current code.

1. Trace the target through `git log -S` / `git log -L`, `git blame`, commit messages, linked PR descriptions/reviews, ADRs, and issue references.
2. Quote or cite what the authors actually wrote (commit SHAs, dates, PR numbers, doc paths).
3. Clearly separate **documented facts** from **inferences**, and state plainly what the record does not answer.
