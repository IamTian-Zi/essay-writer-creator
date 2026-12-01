# essay-writer-creator

A domain-aware parent skill that studies research papers and creates two standalone skills, one for experimental design and one for paper writing.

## Contents

- SKILL.md is the parent skill entrypoint.
- references/ contains the three guides needed by the parent skill.
- examples/ contains two generated domain-specific skill pairs. The MCM pair was derived from the MCM C-paper corpus. The online word-game pair demonstrates transfer to a second domain.

The examples demonstrate the output format and domain-specific decisions. They can be installed independently. The repository excludes source papers, datasets, project reports, and private trial artifacts.

## Use

Load the parent skill and provide research papers or a folder of papers. It derives an experiment-design skill and a paper-writing skill, validates their local resources, and tests them on a held-out task when possible.

## 中文简介

essay-writer-creator 是一个论文领域技能母版。提供一组论文后，它会提炼实验方法、论证结构和证据要求，并生成一份实验设计子技能和一份论文写作子技能。

examples/ 中包含 MCM 和在线猜词两个领域的技能样例，不含其来源论文和数据。

## License

MIT
