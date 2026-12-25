# Social-Ring-Weighted LLM Agent Framework (SWLA)

[中文说明](README_CN.md)

> **Why give the convenience store owner the same compute budget as your partner?**
> SWLA is a proposal for allocating compute unevenly in LLM-based social simulation, inspired by Dunbar's social brain hypothesis.

**Status: a theoretical proposal with one preliminary test. No real model has been tested yet.**

In that test (Section 8.6, fixed total budget, no model calls), the 1/3 rule helped the closest agents but lowered memory coverage over all agents from 59% to 27%, because each outer agent's share was too small to buy anything. Code: [ThreeKingdomCome](https://github.com/Ineedlearn/ThreeKingdomCome), folder `npc_agent`.

## The question

[Generative Agents](https://arxiv.org/abs/2304.03442) (Park et al., 2023) gave 25 LLM agents equal resources. People do not treat everyone in their lives equally, so equal allocation may waste compute on distant relationships and under-serve close ones.

## The hypothesis

Human social networks tend to form nested circles, each about three times larger than the one inside it:

```
~1.5 → ~5 → ~15 → ~50 → ~150
```

[Tamarit et al. (2018)](https://www.pnas.org/doi/10.1073/pnas.1719233115) propose a mechanism: layers appear when relationships differ in cost and a person's total capacity is limited.

SWLA borrows the factor of 3 and applies it to compute per agent:

```
C(n) ∝ 1 / 3^(n-1)
```

Tamarit et al. do not derive this ratio. Their factor of 3 describes circle sizes, and their main analysis assumes that cost per relationship falls linearly.

## Four layers

| Ring | Size | Implementation | Role |
|---|---|---|---|
| Core, n=1 | ~5 (includes the innermost ~1.5) | Full LLM with memory stream, reflection and planning | Emotional anchor, value judgments |
| Close, n=2 | ~15 | Mid-size model, compressed episodic memory | Basic emotional state, conditional behavior |
| Social, n=3 | ~50 | Rule engine with an emotional state vector | Reactions only, no planning |
| Background, n≥4 | 150+ | Statistical sampling | Social pressure field, not individual agents |

## How it should be tested

Hold the total token budget fixed and compare equal, linear and 1/3^(n-1) allocation. Add a control that gives the same unequal shares to randomly chosen agents, to separate the effect of closeness from the effect of unequal allocation. Report inner and outer rings separately.

## Limitations

- The ratio has only a preliminary test without model calls, and real circles vary between people.
- Mapping someone's social circle needs interviews or authorized communication data.
- LLMs lean towards English-language and Western norms.
- LLM social simulation does not replace real surveys.

## Files

| File | Contents |
|---|---|
| `SWLA_paper_EN.pdf`, `SWLA_paper.pdf` | Full paper, English and Chinese |
| `paper/` | Markdown sources and the build script (`python paper/build.py`) |
| `CORRECTIONS.md` | What changed in December 2026 |
