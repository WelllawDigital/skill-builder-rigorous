# Trigger Test — 20 prompts

Format: `<prompt>|<expect_trigger>` where expect_trigger is `true` or `false`.
Lines starting with `#` are comments.
This file is consumed by `scripts/run_trigger_eval.py`.

# === 12 true-positives (varied phrasing, language, length) ===
<exact user prompt 1 that SHOULD trigger>|true
<exact user prompt 2>|true
<exact user prompt 3>|true
<exact user prompt 4>|true
<exact user prompt 5>|true
<exact user prompt 6>|true
<exact user prompt 7>|true
<exact user prompt 8>|true
<exact user prompt 9>|true
<exact user prompt 10>|true
<exact user prompt 11>|true
<exact user prompt 12>|true

# === 6 near-miss true-negatives (same domain, different tool/version) ===
<near-miss prompt 1 — should NOT trigger>|false
<near-miss prompt 2>|false
<near-miss prompt 3>|false
<near-miss prompt 4>|false
<near-miss prompt 5>|false
<near-miss prompt 6>|false

# === 2 totally off-topic true-negatives ===
<off-topic prompt 1>|false
<off-topic prompt 2>|false

# Pass criteria:
# - >= 18/20 correct decisions
# - ZERO off-topic false positives
