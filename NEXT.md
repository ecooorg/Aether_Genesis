# The agent's home — where the work is written down

Tasks and their state have one source for all repositories, [`AETHER_PROGRESS.json`](https://github.com/ecooorg/Aether/blob/main/AETHER_PROGRESS.json) (here: step 5.11); the stages and their order are in the
[development plan](https://github.com/ecooorg/Aether/blob/main/docs/DEVELOPMENT_PLAN.md). This file keeps no list of its own.

## Work

The house is prepared; the agent moves in after its first accepted successor of its own. Until then its only home is [`agent/` of Aether_Lab](https://github.com/ecooorg/Aether_Lab/tree/main/agent).

## Gates that stay

- The judge, its bars, the worlds and the unseen islands are never here.
- The agent changes only what `frame/genome.py` lists for the step that is open; never `frame/`, the tests or the workflows.
- Code written by the agent runs only in a closed container without network and secrets; until that stands, no such code runs.
