# Idea generation in Genesis

What the original Genesis invented and tried on the shared Aether_Lab tasks, what is known about it, and what is still only a design. Reverse uses a different principle (surprise and questions about itself); do not merge the two.

## Principle

The Owner asked for an idea generator built on principles completely different from Reverse's. Where Reverse asks about itself, Genesis works like a population: an idea is a combination of parts; many ideas are tried cheaply on the public examples, and only what passes is submitted. No external model takes part before Stage B, so everything from the idea to the program is Genesis's own search.

## What runs

**Nothing of this runs since 2026-12-25** (Owner decision). The code belongs to the frozen original and stays as a store of ready parts; the tense below is that of the time when it ran. The present agent searches differently: [architecture](https://github.com/ecooorg/Aether/blob/main/docs/UNITED_AGENT_ARCHITECTURE.md).

`scripts/lab_submit.py` submitted hourly and divided its attempts between four strategies (`AdaptiveBudgetAllocator`, cost-normalized UCB over Lab outcomes):

| Strategy | What it tries | Code |
|---|---|---|
| `call-chain-search` | chains of allowed calls | `scripts/lab_submit.py` |
| `skill-acquisition` | chains of declarative skills that match every example | `SkillDefinition` |
| `program-schema-search` | hand-written program templates, and ideas from parts: a selector (which items) crossed with a reducer (what to do with them) | `scripts/lab_programs.py`, `scripts/lab_ideas.py` |
| `bottom-up-search` | small general operations combined into larger programs; programs that behave alike on probe inputs are kept once | `scripts/lab_bottom_up.py` |

A program is ranked by how many of the constants stated in the task it uses, and only one program per behavior is kept. A program must obey the Lab's published syntax rules, reproduce the public examples and keep the declared properties. Generated source is never executed; every program has an equivalent trusted callable. `solve(task)` was the entry point of the Lab's former exam.

## What the results do and do not show

- The parts and the bottom-up operations were chosen after looking at tasks Genesis had not solved. Solving those tasks shows the assistant's guess, not Genesis's invention. Only tasks published later are a clean test.
- Public examples are few, so a wrong program can match them by chance. Four of the first twelve bottom-up submissions were accepted.
- This is a richer set of moves, not motivation: nothing in Genesis yet decides by itself what it is missing.

## Tried without benefit

Do not repeat these without a new reason.

- **World model** (`src/aether_genesis/world_model.py`, logistic regression over published task features). On unseen task families its Brier score was 0.218 against 0.239 for a plain average per agent; on later attempts 0.227 against 0.221; for Genesis itself no gain either way. Nothing calls it.
- **Agreement between candidates**: preferring programs whose answers agree with many others. In development trials the best weight was zero.
- **Learned word cues** from task descriptions overfitted.

## Designed, not built

Superseded on 2026-12-26 by the agent development strategy; kept as ideas.

The Owner chose these building blocks on 2026-12-24: what Genesis already has, widening of options, joint novelty, sleep and evolving heuristics, a model of the agent's own world, and new task features invented from persistent errors. The details below are the assistant's design. Each step goes on only if the previous one shows something.

0. A model of the agent's own small world (tasks, its actions, their consequences) that predicts an idea's fate or says that it does not know, learning only from real verdicts. The first version did not help (see above); it needs far more observations than the Lab's verdicts, for example the free checks on public examples.
1. A population of ideas that gain energy when a task is solved with them and not without them, cross and die. It becomes useful when the space is too large to try in full, which it is not yet.
2. The motive of widening one's options: prefer ideas that open tasks or combinations that were out of reach, and ideas that are new alone and together with others.
3. Sleep: similar surviving ideas are merged into a more general rule, weak ones are forgotten.
4. New task features invented where predictions keep failing. A feature stays only if it improves predictions on tasks it has not seen.
5. Library learning: common fragments of solved programs become new parts. Partial successes guide the search.

Compare every step with a random control of Genesis itself, not directly with Reverse, which has a language model.
