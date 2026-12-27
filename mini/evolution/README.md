# evolution

Evolutionary and local-search optimisation toys.

- `genetic_string.py` — evolve random text into a target phrase with crossover and mutation.
- `hill_climb_tsp.py` — 2-opt hill climbing with random restarts on a random city tour.
- `knapsack_ga.py` — genetic algorithm for 0/1 knapsack, compared against the DP optimum.
- `novelty_search.py` — novelty search vs objective search on a deceptive fitness landscape.
- `island_model.py` — island-model GA with ring migration on deceptive trap blocks.
- `cma_lite.py` — (mu, lambda) evolution strategy with self-adapting step size on Rosenbrock.
- `simulated_annealing.py` — simulated annealing with geometric cooling on a bumpy 1-D function.
- `differential_evolution.py` — DE/rand/1/bin on the Rastrigin function.
- `particle_swarm.py` — particle swarm optimisation homing in on a 2-D target.
- `one_plus_one_es.py` — (1+1) evolution strategy with the 1/5th success rule on the sphere function.
- `tournament_selection.py` — how tournament size sets selection pressure.
- `nsga_front.py` — non-dominated sorting into Pareto fronts for two objectives.
- `roulette_vs_rank.py` — roulette vs rank selection when one individual's raw fitness dwarfs the rest.
- `mutation_rate_sweep.py` — sweeping the (1+1) EA mutation rate on OneMax; ~1/n is the sweet spot.
- `schema_theorem.py` — watching a building block grow through a GA next to the schema-theorem prediction.
