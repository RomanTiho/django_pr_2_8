def dfs_iterative(maze):
    if not maze or not maze[0]:
        return False, []
    
    n = len(maze)
    stack = [(0, 0)]
    parent = {(0, 0): None}
    visited = [[False] * n for _ in range(n)]
    visited[0][0] = True

    while stack:
        x, y = stack.pop()
        if x == n-1 and y == n-1:
            # Відновлюємо шлях
            path = []
            curr = (x, y)
            while curr:
                path.append(curr)
                curr = parent[curr]
            return True, path[::-1]

        for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and maze[nx][ny] == 0 and not visited[nx][ny]:
                visited[nx][ny] = True
                stack.append((nx, ny))
                parent[(nx, ny)] = (x, y)
    
    return False, []