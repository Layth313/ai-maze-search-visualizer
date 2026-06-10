import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch


# Numeric values used to represent each maze cell type.
OPEN_CELL = 0
WALL_CELL = 1
VISITED_CELL = 2
PATH_CELL = 3
START_CELL = 4
GOAL_CELL = 5


# Colors used for the maze visualization.
COLORS = {
    "open": "#FFFFFF",
    "wall": "#111111",
    "visited": "#4C78A8",
    "path": "#59A14F",
    "start": "#F28E2B",
    "goal": "#E15759",
    "grid": "#A0A0A0",
}


def build_display_grid(maze, start, goal, visited_order, path, step):
    """
    Convert the maze and search result into a numeric grid for visualization.

    The step value controls how much of the search process is shown.
    Visited cells are revealed first, then the final path is revealed.
    """
    display_grid = np.full(maze.shape, OPEN_CELL, dtype=int)

    # Mark wall cells from the generated maze.
    display_grid[maze] = WALL_CELL

    visited_count = len(visited_order)
    visible_visited = visited_order[: min(step, visited_count)]

    # After all visited cells are shown, reveal the final path.
    if step > visited_count:
        path_steps = step - visited_count
        visible_path = path[:path_steps]
    else:
        visible_path = []

    # Show explored cells.
    for cell in visible_visited:
        if cell not in (start, goal):
            display_grid[cell] = VISITED_CELL

    # Show the final path over the explored cells.
    for cell in visible_path:
        if cell not in (start, goal):
            display_grid[cell] = PATH_CELL

    # Start and goal should always stay visible.
    display_grid[start] = START_CELL
    display_grid[goal] = GOAL_CELL

    return display_grid


def get_figure_size(maze_size):
    """
    Choose a readable figure size based on the maze dimensions.

    This keeps small mazes readable while preventing larger mazes from
    taking over the Streamlit page.
    """
    return max(3.8, min(5.6, maze_size * 0.28))


def create_color_map():
    """Create the color map used by Matplotlib to draw the maze states."""
    color_map = ListedColormap(
        [
            COLORS["open"],
            COLORS["wall"],
            COLORS["visited"],
            COLORS["path"],
            COLORS["start"],
            COLORS["goal"],
        ]
    )

    bounds = np.arange(-0.5, 6.5, 1)
    norm = BoundaryNorm(bounds, color_map.N)

    return color_map, norm


def create_legend_items():
    """Create a compact legend explaining the maze colors."""
    return [
        Patch(facecolor=COLORS["wall"], edgecolor=COLORS["grid"], label="Wall"),
        Patch(facecolor=COLORS["open"], edgecolor=COLORS["grid"], label="Open"),
        Patch(facecolor=COLORS["visited"], edgecolor=COLORS["grid"], label="Visited"),
        Patch(facecolor=COLORS["path"], edgecolor=COLORS["grid"], label="Path"),
        Patch(facecolor=COLORS["start"], edgecolor=COLORS["grid"], label="Start"),
        Patch(facecolor=COLORS["goal"], edgecolor=COLORS["grid"], label="Goal"),
    ]


def draw_maze(maze, start, goal, visited_order=None, path=None, step=0):
    """
    Draw the maze, explored cells, and final path using Matplotlib.

    The returned figure is displayed in Streamlit with st.pyplot().
    """
    if visited_order is None:
        visited_order = []

    if path is None:
        path = []

    display_grid = build_display_grid(
        maze=maze,
        start=start,
        goal=goal,
        visited_order=visited_order,
        path=path,
        step=step,
    )

    color_map, norm = create_color_map()

    maze_size = maze.shape[0]
    figure_size = get_figure_size(maze_size)

    fig, ax = plt.subplots(figsize=(figure_size, figure_size), dpi=120)
    fig.patch.set_facecolor("white")

    ax.imshow(display_grid, cmap=color_map, norm=norm)

    # Draw grid lines so each cell is easy to see.
    ax.set_xticks(np.arange(-0.5, maze.shape[1], 1), minor=True)
    ax.set_yticks(np.arange(-0.5, maze.shape[0], 1), minor=True)
    ax.grid(which="minor", color=COLORS["grid"], linestyle="-", linewidth=0.35)

    # Hide axis labels because the maze itself is the focus.
    ax.set_xticks([])
    ax.set_yticks([])

    # Keep the maze square and remove extra border space.
    ax.set_aspect("equal")
    ax.set_xlim(-0.5, maze.shape[1] - 0.5)
    ax.set_ylim(maze.shape[0] - 0.5, -0.5)

    # Remove the outer plot border for a cleaner README screenshot.
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.legend(
        handles=create_legend_items(),
        loc="upper center",
        bbox_to_anchor=(0.5, -0.015),
        ncol=6,
        frameon=False,
        fontsize=7,
        handlelength=1,
        handleheight=1,
        columnspacing=0.8,
    )

    fig.tight_layout(pad=0.25)

    return fig