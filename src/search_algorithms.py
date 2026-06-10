from collections import deque
import heapq

from src.maze_generator import get_neighbors


def dfs(maze, start, goal):
    """
    Run Depth-First Search on the maze.

    DFS uses a stack, so it explores deeply down one path before backtracking.
    It does not guarantee the shortest path.
    """
    stack = [(start, [start])]
    visited = set()
    visited_order = []

    while stack:
        current, path = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            return path, visited_order

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return [], visited_order


def bfs(maze, start, goal):
    """
    Run Breadth-First Search on the maze.

    BFS uses a queue, so it explores level by level.
    In an unweighted maze, BFS usually finds the shortest path.
    """
    queue = deque([(start, [start])])
    visited = {start}
    visited_order = []

    while queue:
        current, path = queue.popleft()
        visited_order.append(current)

        if current == goal:
            return path, visited_order

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return [], visited_order


def manhattan_distance(cell, goal):
    """
    Calculate Manhattan distance between two cells.

    This is used by A* as a heuristic because movement is only allowed
    up, down, left, and right.
    """
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def a_star(maze, start, goal):
    """
    Run A* Search on the maze.

    A* uses a priority queue and combines:
    - actual distance from the start
    - estimated distance to the goal

    This helps guide the search toward the goal more efficiently.
    """
    priority_queue = []

    start_cost = 0
    start_priority = start_cost + manhattan_distance(start, goal)

    heapq.heappush(
        priority_queue,
        (start_priority, start_cost, start, [start]),
    )

    visited = set()
    visited_order = []
    best_costs = {start: 0}

    while priority_queue:
        _, current_cost, current, path = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        visited_order.append(current)

        if current == goal:
            return path, visited_order

        for neighbor in get_neighbors(maze, current):
            new_cost = current_cost + 1

            if neighbor not in best_costs or new_cost < best_costs[neighbor]:
                best_costs[neighbor] = new_cost

                priority = new_cost + manhattan_distance(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (priority, new_cost, neighbor, path + [neighbor]),
                )

    return [], visited_order