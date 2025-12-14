import random

def generate_maze(n: int, density: float = 0.3) -> list[list[int]]:
    if not (5 <= n <= 50):
        raise ValueError("N має бути від 5 до 50")

    if density < 0 or density > 0.85:
        density = min(max(density, 0), 0.85)

    maze = [[0 for _ in range(n)] for _ in range(n)]

    path = []
    for i in range(n):
        if i % 2 == 0:
            path.extend([(i, j) for j in range(n)])
        else:
            path.extend([(i, j) for j in range(n-1, -1, -1)])

    for i in range(n):
        if random.random() < 0.7: 
            maze[i][i] = 0

    for i in range(n):
        for j in range(n):
            if (i, j) == (0, 0) or (i, j) == (n-1, n-1):
                continue
            if (i, j) in path and random.random() < 0.7: 
                continue
            if random.random() < density:
                maze[i][j] = 1 

    maze[0][0] = 0
    maze[n-1][n-1] = 0

    return maze