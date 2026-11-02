from collections import deque

def isBipartite(graph):
    n = len(graph)
    colors = [-1] * n

    for i in range(n):
        if colors[i] == -1:
            queue = deque([i])
            colors[i] = 0

            while queue:
                node = queue.popleft()

                for neighbor in graph[node]:
                    if colors[neighbor] == -1:
                        colors[neighbor] = 1 - colors[node]
                        queue.append(neighbor)

                    elif colors[neighbor] == colors[node]:
                        return False

    return True


graph = [
    [1, 3],
    [0, 2],
    [1, 3],
    [0, 2]
]

print(isBipartite(graph))