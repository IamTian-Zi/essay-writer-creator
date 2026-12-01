# essay-writer-creator

> **Compile domain research papers into reusable, evidence-grounded Agent Skills—one for experimental design, one for paper writing.**

`essay-writer-creator` is a domain-aware meta-skill that studies a corpus of research papers, technical reports, or exemplar manuscripts and distills their methodology, validation logic, and argumentative structure into two standalone, composable Codex skills:

1. **`<domain>-experiment-design`**: Turns problem statements and raw data into structured research units, condition-driven model selection branches, baselines, ablation plans, and validation protocols.
2. **`<domain>-paper-writing`**: Organizes claims, selects traceable evidence, generates reproducible figures/tables, and drafts or revises manuscripts according to domain conventions.

Both child skills can be invoked independently or chained together through a lightweight **Research Handoff Table**, allowing seamless transition from experimental execution to final manuscript delivery.

---

## Key Capabilities

- **Traceable Corpus Extraction**: Builds an anchored evidence table from source papers (recording exact file paths, page numbers, sections, equations, and figure/table IDs) rather than relying on lossy summaries.
- **Condition-to-Method Branching**: Compares papers side-by-side along `Problem Constraints → Method Choice → Validation Evidence → Claim Boundaries` to extract actionable selection rules and fallback strategies.
- **Shared Research Handoff Protocol**: Connects experimental outputs and writing inputs via a standardized 6-field schema (*Research Question, Source & Granularity, Method & Validation, Output & Evidence, Downstream & Limits, Status*).
- **Built-in Held-Out Validation**: Benchmarks generated child skills against a vanilla baseline model on held-out tasks and cross-domain shifts before final delivery.

# essay-writer-creator

> **Compile domain research papers into reusable, evidence-grounded Agent Skills—one for experimental design, one for paper writing.**

`essay-writer-creator` is a domain-aware meta-skill that studies a corpus of research papers, technical reports, or exemplar manuscripts and distills their methodology, validation logic, and argumentative structure into two standalone, composable Codex skills:

1. **`<domain>-experiment-design`**: Turns problem statements and raw data into structured research units, condition-driven model selection branches, baselines, ablation plans, and validation protocols.
2. **`<domain>-paper-writing`**: Organizes claims, selects traceable evidence, generates reproducible figures/tables, and drafts or revises manuscripts according to domain conventions.

Both child skills can be invoked independently or chained together through a lightweight **Research Handoff Table**, allowing seamless transition from experimental execution to final manuscript delivery.

---

## Key Capabilities

- **Traceable Corpus Extraction**: Builds an anchored evidence table from source papers (recording exact file paths, page numbers, sections, equations, and figure/table IDs) rather than relying on lossy summaries.
- **Condition-to-Method Branching**: Compares papers side-by-side along `Problem Constraints → Method Choice → Validation Evidence → Claim Boundaries` to extract actionable selection rules, conflict resolutions, and fallback strategies.
- **Shared Research Handoff Protocol**: Connects experimental outputs and writing inputs via a standardized 6-field schema (*Research Question, Source & Granularity, Method & Validation, Output & Evidence, Downstream & Limits, Status*).
- **Built-in Held-Out Validation**: Benchmarks generated child skills against a vanilla baseline model on held-out tasks and cross-domain shifts before final delivery.

---

## Quick Start

1. **Load the meta-skill**: Activate `essay-writer-creator` in your Codex / Agent environment.
2. **Feed a domain corpus & scope**: Provide a folder of exemplar papers and specify the target domain, output format, and optional held-out test task:
   ```text
   Use essay-writer-creator on ./papers/word-game/ (including 2318036.pdf and 2322645.pdf).
   Target domain: online-word-game. Generate the experiment-design and paper-writing skills,
   and verify them on a held-out puzzle prediction task.
---

## Repository Structure

```text
essay-writer-creator/
├── SKILL.md                              # Meta-skill entrypoint and end-to-end workflow
├── references/
│   ├── corpus-extraction.md              # Anchored evidence extraction & cross-paper comparison guide
│   ├── child-skill-design.md             # Specs for experiment/writing skills & handoff schema
│   └── transfer-evaluation.md            # Held-out task benchmarking & domain-shift testing
└── examples/                             # Generated child skill pairs (excluding raw papers/data)
    ├── mcm-*/                            # Derived from an MCM Problem C data-insights corpus
    └── *-word-game-*/                    # Demonstrates cross-domain transfer to online word-game strategy
