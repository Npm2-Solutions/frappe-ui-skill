---
type: llm
target: files
---

The board asks the reason before a card goes to Rejected (`ask`, a reason or a declared form), written with the move;
In progress has `limit: 8` on its lane (a warning that asks, never a refusal); a rejected request has no move out in
`moves` (so a rejection has no Undo); a resolved one may go back to In progress. No act beside the board writes
only the status, and no view switch, lanes or cards are drawn by hand.
