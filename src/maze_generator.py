from collections import deque

import numpy as np


def generate_maze(size=15, obstacle_prob=0.30, seed=None):
    """
    Create a random maze using a NumPy boolean grid.

    False = open path
    True = wall/obstacle
    """
    rng = np.random.default_rng(seed)

    maze = rng.random((size, size)) < obstacle_prob

    # Always keep the start and goal cells open.
    maze[0, 0] = False
    maze[size - 1, size - 1] = False

    return maze


def get_neighbors(maze, node):
    """
    Return all valid neighboring cells from the current position.

    Movement is allowed in four directions:
    up, down, left, and right.
    """
    row, col = node

    directions = [
        (0, 1),   # right
        (1, 0),   # down
        (0, -1),  # left
        (-1, 0),  # up
    ]

    neighbors = []

    for row_change, col_change in directions:
        next_row = row + row_change
        next_col = col + col_change

        within_bounds = (
            0 <= next_row < maze.shape[0]
            and 0 <= next_col < maze.shape[1]
        )

        if within_bounds and not maze[next_row, next_col]:
            neighbors.append((next_row, next_col))

    return neighbors


def is_solvable(maze, start=(0, 0), goal=None):
    """
    Check whether the maze has a valid path from start to goal.

    This uses a simple BFS search because BFS can reliably determine
    whether the goal is reachable.
    """
    if goal is None:
        goal = (maze.shape[0] - 1, maze.shape[1] - 1)

    queue = deque([start])
    visited = {start}

    while queue:
        current = queue.popleft()

        if current == goal:
            return True

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return False


def carve_guaranteed_path(maze, seed=None):
    """
    Open a simple random path from the start to the goal.

    This is used as a backup if random generation creates too many
    blocked mazes. It guarantees the app always has a playable maze.
    """
    rng = np.random.default_rng(seed)

    row = 0
    col = 0
    size = maze.shape[0]

    maze[row, col] = False

    while row < size - 1 or col < size - 1:
        can_move_down = row < size - 1
        can_move_right = col < size - 1

        if can_move_down and can_move_right:
            if rng.random() < 0.5:
                row += 1
            else:
                col += 1
        elif can_move_down:
            row += 1
        elif can_move_right:
            col += 1

        maze[row, col] = False

    return maze


def generate_solvable_maze(size=15, obstacle_prob=0.30, seed=None, max_attempts=100):
    """
    Generate a random maze that has a valid path from start to goal.

    The function first tries to create a naturally solvable random maze.
    If that fails after several attempts, it carves a guaranteed path.
    """
    rng = np.random.default_rng(seed)

    for _ in range(max_attempts):
        attempt_seed = rng.integers(0, 1_000_000_000)

        maze = generate_maze(
            size=size,
            obstacle_prob=obstacle_prob,
            seed=attempt_seed,
        )

        if is_solvable(maze):
            return maze

    # Backup plan: generate one more maze and open a valid route through it.
    fallback_seed = rng.integers(0, 1_000_000_000)

    maze = generate_maze(
        size=size,
        obstacle_prob=obstacle_prob,
        seed=fallback_seed,
    )

    return carve_guaranteed_path(maze, seed=fallback_seed)