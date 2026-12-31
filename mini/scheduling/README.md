# scheduling

CPU scheduling algorithm demos, standard library only. Each runs with no args as a demo + self-check.

- `round_robin.py` — round-robin with a time quantum; returns timeline and finish times.
- `sjf.py` — non-preemptive shortest-job-first and preemptive shortest-remaining-time-first.
- `priority_aging.py` — priority scheduling with aging to prevent starvation.
- `fcfs_metrics.py` — first-come-first-served with finish, turnaround and waiting times.
- `edf.py` — earliest-deadline-first real-time simulation with a utilization check.
- `mlfq.py` — multi-level feedback queue with growing quanta per level.
- `lottery.py` — lottery scheduling with a seeded ticket draw per quantum.
- `stride.py` — deterministic stride scheduling (proportional share by pass values).
- `gantt.py` — ASCII Gantt chart renderer for any timeline.
- `rate_monotonic.py` — rate-monotonic analysis: Liu-Layland bound and exact response times.
- `fair_share.py` — fair-share scheduling: equal CPU per user, then per process.
- `convoy_effect.py` — convoy effect: FCFS waiting penalty versus shortest-first order.
