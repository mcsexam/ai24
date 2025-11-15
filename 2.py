from queue import PriorityQueue

def heuristic(a, b):
    """Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(start, goal, grid):
    open_set = PriorityQueue()
    # start with f = heuristic(start, goal)
    open_set.put((heuristic(start, goal), start))

    came_from = {}
    g_score = {start: 0}
    closed = set()

    while not open_set.empty():
        _, current = open_set.get()

        # skip nodes we've already expanded
        if current in closed:
            continue

        if current == goal:
            # reconstruct path from start -> goal
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]

        closed.add(current)

        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            neighbor = (current[0] + dx, current[1] + dy)

            # check bounds and whether neighbor is walkable (0 = free, 1 = obstacle)
            if (0 <= neighbor[0] < len(grid) and
                0 <= neighbor[1] < len(grid[0]) and
                grid[neighbor[0]][neighbor[1]] == 0):

                tentative_g = g_score[current] + 1

                if tentative_g < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f = tentative_g + heuristic(neighbor, goal)
                    open_set.put((f, neighbor))

    return None

if __name__ == "__main__":
    grid = [
        [0, 0, 0],
        [1, 1, 0],
        [0, 0, 0]
    ]

    start, goal = (0, 0), (2, 2)
    path = a_star(start, goal, grid)
    print("Path:", path if path else "No path found")
