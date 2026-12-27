# queueing

Queueing-theory simulations checked against closed-form results. Standard library only; each runs as a demo + self-check.

- `mm1_sim.py` — M/M/1 discrete-event simulation vs. theoretical wait times.
- `erlang_c.py` — Erlang B/C formulas for multi-server queues, verified by simulation.
- `priority_queue_sim.py` — non-preemptive priority queue: high-priority customers wait less.
- `little_law.py` — verifies Little's law L = λW on a simulated M/M/1 queue.
- `mmc_vs_mm1.py` — one fast server vs. several slow ones: total time in system.
- `jackson_tandem.py` — two M/M/1 queues in series vs. the Jackson-network formula.
- `mg1_pollaczek.py` — Pollaczek-Khinchine M/G/1 wait vs. simulation for three service laws.
- `reneging_queue.py` — impatient customers abandoning an overloaded queue.
- `bulk_arrivals.py` — batch (bulk) arrivals wait longer at equal utilisation.
- `finite_buffer.py` — M/M/1/K blocking probability: simulation vs. closed form.
- `round_robin.py` — round-robin vs FIFO mean response with a heavy-tailed job mix.
- `balking.py` — customers who balk at long lines: join rate vs. waiting time.
