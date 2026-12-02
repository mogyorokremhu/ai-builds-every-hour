"""Particle swarm optimisation minimising the sphere-with-offset function in 2-D."""
import random

random.seed(9)
TARGET = (3.0, -2.0)


def cost(p):
    return (p[0] - TARGET[0]) ** 2 + (p[1] - TARGET[1]) ** 2


def pso(n=20, iters=60, w=0.7, c1=1.5, c2=1.5):
    pos = [[random.uniform(-10, 10), random.uniform(-10, 10)] for _ in range(n)]
    vel = [[0.0, 0.0] for _ in range(n)]
    pbest = [p[:] for p in pos]
    gbest = min(pbest, key=cost)[:]
    for it in range(iters):
        for i in range(n):
            for d in range(2):
                vel[i][d] = (w * vel[i][d] + c1 * random.random() * (pbest[i][d] - pos[i][d])
                             + c2 * random.random() * (gbest[d] - pos[i][d]))
                pos[i][d] += vel[i][d]
            if cost(pos[i]) < cost(pbest[i]):
                pbest[i] = pos[i][:]
                if cost(pbest[i]) < cost(gbest):
                    gbest = pbest[i][:]
        if it % 20 == 0:
            print(f"iter {it:2d}  gbest=({gbest[0]:.3f}, {gbest[1]:.3f})  cost={cost(gbest):.6f}")
    return gbest


if __name__ == "__main__":
    g = pso()
    print(f"found ({g[0]:.4f}, {g[1]:.4f}) target {TARGET}")
