# Conway's Game of Life

**Course:** SE307 – Software Engineering  
**Topic Code:** SE307-52  
**Project Type:** Individual Project

## 1. Project Overview

Conway's Game of Life is a cellular automaton originally created by mathematician John Horton Conway.

This project implements the simulation using Python and Tkinter. It uses a two-dimensional grid in which every cell can be either alive or dead. The state of each cell changes between generations according to four mathematical rules.

The application provides an interactive graphical interface that allows users to create patterns, control the simulation, observe population changes, and save or load their configurations.

## 2. Rules of the Game

The simulation follows four rules:

1. **Underpopulation:** A living cell with fewer than two living neighbours dies.
2. **Survival:** A living cell with two or three living neighbours survives.
3. **Overpopulation:** A living cell with more than three living neighbours dies.
4. **Reproduction:** A dead cell with exactly three living neighbours becomes alive.

All cells are evaluated using the same generation of the grid before the next generation is displayed.

## 3. Implemented Features

### Simulation
- 40 × 80 interactive grid.
- Manual cell activation and deactivation using mouse clicks.
- Automatic simulation with Start and Pause controls.
- Manual advancement to the next generation.
- Adjustable simulation speed (50–1000 milliseconds).
- Random pattern generation.

### Built-in Patterns

The application includes 12 predefined patterns:

- Block
- Beehive
- Loaf
- Boat
- Blinker
- Toad
- Beacon
- Glider
- Lightweight Spaceship
- R-Pentomino
- Acorn
- Gosper Glider Gun

### Interface
- Fullscreen and windowed modes.
- Live generation counter.
- Living-cell counter.
- Simulation status indicator.
- Keyboard shortcuts.

### Population Statistics
A separate statistics window provides:
- Current population.
- Peak population.
- Average population.
- Number of recorded samples.
- Population history graph.

The application records up to 1,000 population samples.

### File Management
- Save grid configurations in JSON format.
- Load previously saved configurations.
- Preserve generation numbers and population history.
- Validate loaded grid dimensions and cell values.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| Tkinter Canvas | Grid and cell visualization |
| Random | Random pattern generation |
| JSON | Saving and loading patterns |

The project uses Python's standard library and does not require external datasets, APIs, or third-party Python packages.

## 5. Installation and Execution

### Requirements
- Python 3 installed.
- Tkinter available in the Python installation.

### How to Run

1. Clone or download this repository.
2. Open the project directory.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

No additional pip installations are required.

## 6. Application Controls

| Control | Function |
|---|---|
| Start / Pause | Starts or pauses the simulation |
| Next Generation | Advances one generation |
| Random Pattern | Generates a random configuration |
| Save Pattern | Saves the current grid and history |
| Load Pattern | Loads a saved configuration |
| Reset Generation | Resets the generation counter |
| Statistics | Opens population statistics |
| Clear | Removes all living cells |
| F11 | Toggles fullscreen |
| Esc | Exits fullscreen |
| Space | Starts or pauses |
| N | Advances one generation |
| R | Resets generation count |
| C | Clears the grid |
| H | Opens statistics |
| Ctrl + S | Saves a pattern |
| Ctrl + O | Loads a pattern |

## 7. Main Implementation

The simulation is organized into several main functions:

- `count_neighbors()`: Counts the living neighbours surrounding a cell.
- `next_generation()`: Calculates the next state of the entire grid using Conway's rules.
- `draw_cell()`: Updates the visual appearance of an individual cell.
- `draw_all_cells()`: Redraws the complete grid.
- `run_simulation()`: Controls automatic generation updates.
- `toggle_simulation()`: Starts or pauses the simulation.
- `load_pattern()`: Loads predefined patterns.
- `save_pattern()`: Saves the current configuration.
- `load_saved_pattern()`: Restores a saved configuration.
- `update_statistics_window()`: Updates population statistics and the graph.

A separate grid is created for each new generation to ensure that cell updates do not affect the calculations of other cells in the same generation.

## 8. Limitations

- The simulation uses a fixed 40 × 80 grid.
- Cells outside the grid boundaries are not included in neighbour calculations.
- The application does not use wrap-around boundaries.
- Saved configurations must match the application's grid dimensions.
- Population history is limited to 1,000 samples.

## 9. Project Structure

```text
conways-game-of-life/
│
├── main.py
├── README.md
└── .gitignore
```

## 10. External Libraries and AI Assistance

The project uses Python standard-library modules, including Tkinter, Random, and JSON.

ChatGPT was used as an AI assistance tool for project planning, code development, debugging, feature improvements, and understanding the implementation.

The final application was integrated and tested by the student.

## 11. Individual Contribution

**Student Name:** [Your Full Name]  
**Student Number:** [Your Student Number]  
**GitHub Username:** [Your GitHub Username]

The student worked on project setup, application development, feature integration, testing, documentation, and final preparation, with AI assistance as described above.

## 12. Presentation Video

**Video Link:** [Insert presentation video link]

The presentation will demonstrate the application, explain the simulation rules, and describe the main implementation decisions.
