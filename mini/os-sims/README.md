# os-sims

Operating-system algorithm simulators, standard library only. Run each file directly.

- `cpu_scheduling.py` — FCFS vs SJF vs Round Robin: average turnaround and wait.
- `page_replacement.py` — FIFO, LRU and Optimal page faults for 1–5 frames.
- `disk_scheduling.py` — FCFS, SSTF and SCAN head movement.
- `banker.py` — Banker's algorithm: safe sequence and request granting.
- `memory_alloc.py` — first-fit, best-fit and worst-fit contiguous allocation.
- `deadlock_detect.py` — wait-for graph cycle detection.
- `mlfq.py` — multi-level feedback queue with demotion on quantum use.
- `producer_consumer.py` — bounded buffer with counting semaphores.
- `tlb_sim.py` — LRU TLB hit rate and effective access time.
- `rate_monotonic.py` — Liu–Layland bound and exact response-time analysis.
- `edf_scheduler.py` — earliest-deadline-first timeline with deadline-miss detection.
- `buddy_allocator.py` — buddy memory allocator with split and coalesce.
- `clock_page_replacement.py` — second-chance (clock) replacement compared with FIFO.
- `lottery_scheduler.py` — ticket-proportional CPU shares, expected vs actual.
- `dining_philosophers.py` — naive forks deadlock; resource ordering avoids it.
- `aging_priority.py` — priority scheduling with aging prevents starvation.
- `thrashing_working_set.py` — working-set sizes and LRU faults versus frame count.
- `raid_parity.py` — XOR parity rebuild and RAID capacity by level.
