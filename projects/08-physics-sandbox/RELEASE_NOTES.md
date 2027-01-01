# Release notes — Physics Sandbox 1.0

A dependency-free 2D rigid-body engine in plain ES modules, with a browser sandbox layer on top.
137 source modules, 138 test files, 779 tests (`npm test`).

## What is in 1.0
- **Core (phases 1-7):** vector/rotation math, bodies and shapes (circles, convex polygons), sweep-and-prune and spatial-hash broadphases, SAT/GJK narrowphase, sequential-impulse contact solver with warm starting, islands and sleeping, joints (distance, revolute, prismatic, spring, weld, rope, mouse).
- **Sandbox (phases 8-12):** canvas renderer, picking/drag/throw interaction, prebuilt scenes (stack, dominoes, cradle, car, ragdoll, catapult, funnel, bridge), versioned scene format with migration and share links, and a property-panel editor with undo/redo history.
- **Simulation depth (phases 13-16):** materials, wind, gravity zones, attractors, conveyors, water, collision filtering and contact events, speculative contacts and time-of-impact CCD, compound bodies, cloth, soft and pressure blobs.
- **Tooling (phases 17-18):** debug drawing, energy graph, solver trace, determinism checker, frame profiler, perf budgets, benchmark scenes.
- **Games (phase 19):** launcher game, pinball, marble run, puzzle levels with star scores, challenge cards, replay recording.
- **Polish (phase 20):** touch support, settings with persistence, accessibility (WCAG contrast audit, reduced motion, focus ring, live region), user guide, architecture doc, final audit (`node src/audit.js`).

## Known limits
- 2D only; shapes are circles and convex polygons (concave shapes via compounds).
- Solver is iterative; very tall stacks need more iterations or substeps.
- Determinism holds for one engine build and one JS runtime; float results may differ across engines.

## Docs
[User guide](docs/USER_GUIDE.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](ROADMAP.md)
