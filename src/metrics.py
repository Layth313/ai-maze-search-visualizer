import time


def evaluate_algorithm(name, algorithm, maze, start, goal):
    """
    Run one search algorithm and return its performance results.

    This keeps the timing and metrics separate from the search logic,
    so DFS, BFS, and A* can stay focused only on pathfinding.
    """
    start_time = time.perf_counter()

    path, visited_order = algorithm(
        maze=maze,
        start=start,
        goal=goal,
    )

    end_time = time.perf_counter()

    success = bool(path) and path[-1] == goal

    return {
        "name": name,
        "success": success,
        "path": path,
        "visited_order": visited_order,
        "path_length": len(path) if success else 0,
        "nodes_expanded": len(visited_order),
        "execution_time": end_time - start_time,
    }