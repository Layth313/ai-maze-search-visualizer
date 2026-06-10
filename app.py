import streamlit as st

from src.maze_generator import generate_solvable_maze
from src.search_algorithms import dfs, bfs, a_star
from src.metrics import evaluate_algorithm
from src.visualizer import draw_maze


# Search algorithms available in the app.
ALGORITHMS = {
    "DFS": dfs,
    "BFS": bfs,
    "A*": a_star,
}

# Short explanations shown in the sidebar when an algorithm is selected.
ALGORITHM_DESCRIPTIONS = {
    "DFS": "Depth-First Search explores as far as possible down one path before backtracking.",
    "BFS": "Breadth-First Search explores level by level and usually finds the shortest path in an unweighted maze.",
    "A*": "A* Search uses a heuristic to guide the search toward the goal more efficiently.",
}


def reset_results():
    """Clear previous algorithm results when a new maze is generated."""
    st.session_state.result = None
    st.session_state.comparison_results = []


def create_new_maze(size, obstacle_density, seed):
    """Generate a new solvable maze and reset previous search results."""
    st.session_state.maze = generate_solvable_maze(
        size=size,
        obstacle_prob=obstacle_density,
        seed=seed,
    )
    reset_results()


def get_start_and_goal(maze):
    """Use the top-left cell as the start and the bottom-right cell as the goal."""
    start = (0, 0)
    goal = (maze.shape[0] - 1, maze.shape[1] - 1)
    return start, goal


def show_centered_figure(fig):
    """
    Display a Matplotlib figure in the center of the page.

    This prevents the maze from stretching too wide in Streamlit and makes
    the visualization easier to capture in README screenshots.
    """
    left_column, center_column, right_column = st.columns([1, 3, 1])

    with center_column:
        st.pyplot(fig, use_container_width=False)


# Page setup.
st.set_page_config(
    page_title="AI Maze Search Visualizer",
    layout="wide",
)

st.title("AI Maze Search Visualizer")
st.write(
    "Visualize and compare DFS, BFS, and A* search algorithms on randomly generated mazes."
)

# Store maze and algorithm results so they persist while the user interacts with the app.
if "maze" not in st.session_state:
    st.session_state.maze = None

if "result" not in st.session_state:
    st.session_state.result = None

if "comparison_results" not in st.session_state:
    st.session_state.comparison_results = []


# Sidebar controls let the user adjust the maze and choose search behavior.
with st.sidebar:
    st.header("Maze Settings")

    maze_size = st.slider(
        "Maze size",
        min_value=5,
        max_value=40,
        value=12,
        step=1,
        help="Controls the width and height of the maze grid.",
    )

    obstacle_density = st.slider(
        "Obstacle density",
        min_value=0.10,
        max_value=0.45,
        value=0.30,
        step=0.05,
        help="Higher values create more walls and make the maze harder.",
    )

    use_seed = st.checkbox(
        "Use fixed random seed",
        value=False,
        help="Use this if you want the same maze to generate again.",
    )

    seed = None
    if use_seed:
        seed = st.number_input(
            "Random seed",
            min_value=0,
            value=42,
            step=1,
        )

    st.divider()

    st.header("Algorithm Settings")

    selected_algorithm = st.selectbox(
        "Choose algorithm",
        options=list(ALGORITHMS.keys()),
    )

    st.caption(ALGORITHM_DESCRIPTIONS[selected_algorithm])

    generate_button = st.button("Generate New Maze", use_container_width=True)
    run_button = st.button("Run Selected Algorithm", use_container_width=True)
    compare_button = st.button("Compare All Algorithms", use_container_width=True)


# Create the first maze automatically when the app opens.
if st.session_state.maze is None:
    create_new_maze(maze_size, obstacle_density, seed)

if generate_button:
    create_new_maze(maze_size, obstacle_density, seed)

maze = st.session_state.maze
start, goal = get_start_and_goal(maze)


# Run one selected algorithm and store the result for visualization.
if run_button:
    algorithm_function = ALGORITHMS[selected_algorithm]

    st.session_state.result = evaluate_algorithm(
        name=selected_algorithm,
        algorithm=algorithm_function,
        maze=maze,
        start=start,
        goal=goal,
    )

    st.session_state.comparison_results = []


# Run all algorithms on the same maze for a fair comparison.
if compare_button:
    comparison_results = []

    for algorithm_name, algorithm_function in ALGORITHMS.items():
        result = evaluate_algorithm(
            name=algorithm_name,
            algorithm=algorithm_function,
            maze=maze,
            start=start,
            goal=goal,
        )
        comparison_results.append(result)

    st.session_state.comparison_results = comparison_results
    st.session_state.result = None


visual_tab, metrics_tab, explanation_tab = st.tabs(
    ["Visualization", "Metrics", "How It Works"]
)


# Visualization tab displays the maze, visited cells, and final path.
with visual_tab:
    st.subheader("Maze Visualization")

    result = st.session_state.result

    if result:
        total_steps = len(result["visited_order"]) + len(result["path"])

        step = st.slider(
            "Search progress",
            min_value=0,
            max_value=max(total_steps, 1),
            value=max(total_steps, 1),
            step=1,
            help="Move the slider to see how the search explored the maze.",
        )

        fig = draw_maze(
            maze=maze,
            start=start,
            goal=goal,
            visited_order=result["visited_order"],
            path=result["path"],
            step=step,
        )

        show_centered_figure(fig)

    else:
        fig = draw_maze(
            maze=maze,
            start=start,
            goal=goal,
            visited_order=[],
            path=[],
            step=0,
        )

        show_centered_figure(fig)
        st.info("Generate a maze, then run an algorithm to see the search result.")


# Metrics tab shows path length, nodes expanded, execution time, and success/failure.
with metrics_tab:
    st.subheader("Algorithm Results")

    if st.session_state.result:
        result = st.session_state.result

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Status", "Success" if result["success"] else "Failed")

        with col2:
            st.metric("Path Length", result["path_length"])

        with col3:
            st.metric("Nodes Expanded", result["nodes_expanded"])

        with col4:
            st.metric("Execution Time", f"{result['execution_time']:.6f}s")

    elif st.session_state.comparison_results:
        table_data = []

        for result in st.session_state.comparison_results:
            table_data.append(
                {
                    "Algorithm": result["name"],
                    "Status": "Success" if result["success"] else "Failed",
                    "Path Length": result["path_length"],
                    "Nodes Expanded": result["nodes_expanded"],
                    "Execution Time": f"{result['execution_time']:.6f}s",
                }
            )

        st.dataframe(table_data, use_container_width=True, hide_index=True)

        successful_results = [
            result for result in st.session_state.comparison_results if result["success"]
        ]

        if successful_results:
            best_path = min(
                successful_results,
                key=lambda item: item["path_length"],
            )

            fastest = min(
                successful_results,
                key=lambda item: item["execution_time"],
            )

            st.write(f"**Shortest successful path:** {best_path['name']}")
            st.write(f"**Fastest successful search:** {fastest['name']}")
        else:
            st.warning("No algorithm found a valid path through this maze.")

    else:
        st.info("Run an algorithm or compare all algorithms to view metrics.")


# Explanation tab gives the user a quick summary of the algorithms and color meanings.
with explanation_tab:
    st.subheader("Project Overview")

    st.write(
        "This app generates a solvable maze and compares three search algorithms: "
        "DFS, BFS, and A*. The start position is the top-left cell, and the goal "
        "is the bottom-right cell."
    )

    st.markdown(
        """
        **DFS** uses a stack and explores deeply before backtracking.

        **BFS** uses a queue and explores evenly outward from the start.

        **A\\*** uses a priority queue and a Manhattan distance heuristic to move toward the goal.
        """
    )

    st.subheader("Color Guide")

    st.markdown(
        """
        - **Black** = wall
        - **White** = open cell
        - **Blue** = visited/search explored cells
        - **Green** = final path
        - **Orange** = start
        - **Red** = goal
        """
    )