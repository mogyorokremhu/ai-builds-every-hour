# mazes

Maze generation and solving in the terminal (standard library only).

- `recursive_backtracker.py` — perfect maze via randomized DFS: `python recursive_backtracker.py [w h seed]`.
- `maze_solver.py` — generates a maze and draws the BFS shortest path with dots.
- `kruskal_maze.py` — perfect maze via randomized Kruskal with union-find.
- `wilson_maze.py` — perfect maze via Wilson's loop-erased random walks.
- `braid_maze.py` — braid maze (loops) by removing dead ends from a Wilson maze.
- `maze_stats.py` — dead-end statistics for both kinds.
- `sidewinder_maze.py` — sidewinder algorithm: row runs with one upward link each.
- `binary_tree_maze.py` — binary-tree maze (north/east carving).
- `maze_check.py` — verifies generators produce perfect mazes (connected, no loops).
- `aldous_broder_maze.py` — unbiased perfect maze from a random walk (Aldous-Broder).
- `dead_end_filler.py` — solves a maze by filling dead ends until only the route remains.
- `maze_unicode.py` — renders a maze with Unicode box-drawing characters.
- `prim_maze.py` — perfect maze via randomized Prim frontier growth.
- `maze_longest_path.py` — maze diameter (longest shortest path) by double BFS.
- `maze_difficulty.py` — simple difficulty score from dead ends and path length.
