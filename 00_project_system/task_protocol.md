# Task protocol

*Four-phase lifecycle for every Photon Mountain task. Implemented by `.claude/skills/pm-task-closeout`; this file stays canonical if the two disagree.*

```mermaid
flowchart LR
  P1["1 · Plan<br/>Brief in tasks.md or Issue"] --> P2["2 · Start<br/>Read CLAUDE.md + context + targets"]
  P2 --> P3["3 · Review<br/>Voice, Three Clocks, Build & CI Gates"]
  P3 --> P4["4 · End<br/>Update tasks.md, Board #7, Wiki, CLAUDE.md"]
```

## Phase checklist

| Phase | Required actions | Gate / exception |
| --- | --- | --- |
| **1 · Plan** | Record objective, targets, and checks (`tasks.md` or Issue). Map where done updates land. | Skip separate briefs for single-file edits. |
| **2 · Start** | Read [`CLAUDE.md`](../CLAUDE.md), [`project_context.md`](../project_context.md), and target files. Branch from `main` before editing. | Ask clarifying scope questions upfront. |
| **3 · Review** | Run `voice_lint.py`, three-clocks review, `brand_tokens.py --self-test`, and `marker_parity.py`. Dispatch cloud builds via [`.github/cloud-test.json`](../.github/cloud-test.json) and pass pinned-SHA review. | Vision or brand changes require Paul's sign-off. |
| **4 · End** | Merge PR, update [`tasks.md`](tasks.md), Board `#7`, [Wiki](https://github.com/Colorado-Startups/photon-mountain/wiki), and [`CLAUDE.md`](../CLAUDE.md). Update `cowork_project_instructions.md` counter if edited. | Mark done only after live verification passes. |
