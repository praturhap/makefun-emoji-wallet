# Mock Judge

## Candidates

| # | Emoji | Unicode name | Bytes (UTF-8) | Wallet mood |
|---|-------|--------------|---------------|-------------|
| 1 | 🫠 | MELTING FACE (U+1FAE0) | 4 | wallet liquefying, slow-motion loss |
| 2 | 💀 | SKULL (U+1F480) | 4 | wallet is dead |
| 3 | 🩸 | DROP OF BLOOD (U+1FA78) | 4 | bleeding portfolio |
| 4 | 🪫 | LOW BATTERY (U+1FAAB) | 4 | drained, nearly empty |
| 5 | 📉 | CHART WITH DOWNWARDS TREND (U+1F4C9) | 4 | crash (but a chart, not a wallet) |
| 6 | 🧊 | ICE CUBE (U+1F9CA) | 4 | frozen in fear |
| 7 | 😭 | LOUDLY CRYING FACE (U+1F62D) | 4 | sobbing over balance |
| 8 | 🕳️ | HOLE (U+1F573 + U+FE0F) | 7 | empty hole where money was |

## Scoring (1–5 per criterion; C1 wallet mood, C2 funny, C3 painfully accurate, C4 instantly understood, C5 single emoji)

| Emoji | C1 | C2 | C3 | C4 | C5 | Notes |
|-------|----|----|----|----|----|-------|
| 🫠 | 5 | 5 | 5 | 4 | 5 | Funniest: the "smiling while melting" coping face |
| 💀 | 5 | 4 | 4 | 5 | 5 | Universal but common |
| 🩸 | 4 | 3 | 4 | 4 | 5 | Bleeding is cliché |
| 🪫 | 4 | 3 | 4 | 3 | 5 | Reads as battery |
| 📉 | 3 | 2 | 4 | 5 | 5 | Chart, not wallet |
| 🧊 | 3 | 2 | 3 | 3 | 5 | Ambiguous |
| 😭 | 4 | 3 | 3 | 5 | 5 | Generic sadness |
| 🕳️ | 4 | 3 | 4 | 3 | 3 | 7 bytes, variation selector |

## Pairwise verdicts

- 🫠 vs 💀: C1 tie; C2 🫠 funnier (smiling through the melt). **🫠**
- 🫠 vs 🩸: C1 🫠 shows mood more directly; C2 🫠. **🫠**
- 🫠 vs 😭: C1 close; C2 🫠 sharper comic hit. **🫠**
- 🫠 vs 📉: C1 🫠 (📉 is a chart). **🫠**
- 💀 vs 🩸: C4/C2 💀. **💀**
- 💀 vs 😭: C2/C3 💀. **💀**
- 🪫 vs 🧊: C1/C3 🪫. **🪫**
- 🕳️ vs 🪫: C5 and byte count favor 🪫. **🪫**

## Winner: 🫠 (4 bytes)

It wins on the highest-priority criteria (clear wallet mood, funniest, painfully accurate: the dead-eyed smile of someone watching their balance puddle), is a single plain codepoint at the minimum 4 bytes for tie-breaks, and avoids any ZWJ/variation selectors.
