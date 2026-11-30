# queueing

Queueing-theory simulations checked against closed-form results. Standard library only; each runs as a demo + self-check.

- `mm1_sim.py` — M/M/1 discrete-event simulation vs. theoretical wait times.
- `erlang_c.py` — Erlang B/C formulas for multi-server queues, verified by simulation.
- `priority_queue_sim.py` — non-preemptive priority queue: high-priority customers wait less.
