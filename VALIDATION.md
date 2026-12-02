# Validation — 2026-12-02

## Package checks

- Codex skill validator: valid frontmatter and skill structure.
- Skill references resolve to files in this package.
- Codex UI metadata includes the skill invocation name.
- Published package excludes raw chat logs, account email, credentials, viewer usernames, and private media.

## VO counter

The CLI was executed against these cases:

| Input | Expected | Observed |
|---|---|---|
| 1,499 characters | Accept | Pass |
| 1,500 characters | Reject | Pass |
| UTF-8 BOM, emoji, CRLF | Exclude BOM; count the emoji as one code point and CR/LF separately | Pass |
| Explicit limit override | Use supplied limit | Pass |

The counter reports code points rather than bytes or UTF-16 units. It does not check story quality or audio duration.

## Sampled behavior

Two fresh-assistant scenarios were compared without and with the skill:

1. **VO only: accidental spellbook curse plus romance.** The unaided sample changed the curse into an intentional romantic trap. The skill-guided sample preserved an accidental cause and added romance through concern and continued handholding. It delivered VO without a timeline or production prompt.
2. **Timeline and production only: custom cast, manual Studio recording, natural running speed.** The skill-guided sample separated the two artifacts, retained the supplied cast, used cue references rather than rewriting VO, labeled timing provisional, and kept a short running path at normal tempo. It did not introduce a render pipeline or claim Studio had been inspected.

These are small behavior samples, not a statistical evaluation, proof of universal compliance, or a guarantee of future model outputs. No Studio project, video playback, or YouTube account was used for this validation.
