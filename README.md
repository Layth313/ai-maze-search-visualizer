# AI Maze Search Visualizer

An interactive Python app that visualizes and compares DFS, BFS, and A* search algorithms through maze pathfinding.

The project demonstrates how different search strategies explore a maze, find paths, and perform based on metrics such as path length, nodes expanded, and execution time. Users can generate solvable mazes and adjust maze settings to test how each algorithm behaves under different conditions.

## Features

* Interactive Streamlit browser interface
* Random maze generation with adjustable size and obstacle density
* Solvable maze generation to ensure a valid route exists
* DFS, BFS, and A* search implementations
* Search progress visualization with visited cells and final path
* Algorithm comparison table
* Metrics for path length, nodes expanded, execution time, and success status
* Optional fixed random seed for repeatable maze generation
* Clean color-coded maze display

## Tech Stack

* Python
* Streamlit
* NumPy
* Matplotlib

## Screenshots

### Main Maze Visualization

![Main maze visualization](docs/screenshots/main-maze-visualization.png)

### BFS Search Result

![BFS search result](docs/screenshots/bfs-search-result.png)

### Algorithm Comparison Metrics

![Algorithm comparison metrics](docs/screenshots/algorithm-comparison-metrics.png)

## How It Works

The app generates a maze as a grid where each cell is either open or blocked by a wall. The start cell is placed in the top-left corner, and the goal cell is placed in the bottom-right corner.

The user can choose one algorithm to visualize or compare all algorithms on the same maze.

Supported algorithms:

* **DFS** — explores deeply down one path before backtracking
* **BFS** — explores level by level and finds the shortest path in an unweighted maze
* **A*** — uses Manhattan distance to guide the search toward the goal

The visualization uses color-coded cells:

* **Black** = wall
* **White** = open cell
* **Blue** = visited/search explored cell
* **Green** = final path
* **Orange** = start
* **Red** = goal

## Project Structure

```text
ai-maze-search-visualizer/
  app.py
  requirements.txt
  README.md
  .gitignore

  src/
    __init__.py
    maze_generator.py
    search_algorithms.py
    metrics.py
    visualizer.py

  docs/
    screenshots/
      main-maze-visualization.png
      bfs-search-result.png
      algorithm-comparison-metrics.png
```

## File Overview

```text
app.py
```

Main Streamlit app. Handles the user interface, sidebar controls, tabs, algorithm selection, and result display.

```text
src/maze_generator.py
```

Generates random mazes and checks that each maze has a valid path from start to goal.

```text
src/search_algorithms.py
```

Contains the DFS, BFS, and A* search algorithm implementations.

```text
src/metrics.py
```

Runs each algorithm and records success status, path length, nodes expanded, and execution time.

```text
src/visualizer.py
```

Draws the maze, visited cells, final path, start, and goal using Matplotlib.

## Running the Project Locally

### Prerequisites

* Python 3
* pip

### 1. Install Dependencies

From the project folder, run:

```bash
py -m pip install -r requirements.txt
```

If `py` does not work, use:

```bash
python -m pip install -r requirements.txt
```

### 2. Start the Streamlit App

Run:

```bash
py -m streamlit run app.py
```

If needed, use:

```bash
python -m streamlit run app.py
```

The app should open in your browser at:

```text
http://localhost:8501
```

## Example Use Cases

* Generate a maze and visualize how DFS explores it
* Compare BFS and A* on path length and nodes expanded
* Adjust obstacle density to see how maze difficulty affects search performance
* Use a fixed random seed to repeat the same maze for testing

## Status

Completed as an AI search course project, then improved and expanded into an interactive Streamlit app for portfolio use.
