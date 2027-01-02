# Aether Genesis — where the work is written down

Tasks and their state have one source for all repositories, [`AETHER_PROGRESS.json`](https://github.com/ecooorg/Aether/blob/main/AETHER_PROGRESS.json); the stages and their order are in the
[development plan](https://github.com/ecooorg/Aether/blob/main/docs/DEVELOPMENT_PLAN.md). This file keeps no list of its own.

## Work

None now: the repository is frozen and only kept working. It is to become the home of the agent after the agent's first accepted successor of its own
([Agent architecture](https://github.com/ecooorg/Aether/blob/main/docs/AGENT_ARCHITECTURE.md), section 5). The main work is done in Aether_Lab.

## Gates that stay

- The frozen originals are not changed.
- Code of a candidate or challenger runs only in Aether_Lab's isolation.
- `evolution_enabled: false` and `test_evolution_enabled: false` stay; Stage B stays NO-GO. These are
  the flags of the frozen originals; the agent of the seven goals evolves by generations (development plan, section 6).
