

# Conway's Game of Life

**Course:** SE307 – Software Engineering  
**Topic Code:** SE307-52

## 1. About the Project

This project is a Python implementation of Conway's Game of Life. It is a cellular automaton where cells live, die, or become alive depending on the number of living cells around them.

The simulation runs on a grid where each cell has two possible states: alive or dead. The cells change their states automatically from one generation to the next by following four simple rules.

I developed this project to understand how cellular automata work and how they can be implemented using Python. I also wanted to make the simulation interactive, so users can create their own patterns and see how they develop over time.

## 2. Rules of the Game

The simulation follows four rules:

1. **Underpopulation:** A living cell with fewer than two living neighbours dies.
2. **Survival:** A living cell with two or three living neighbours stays alive.
3. **Overpopulation:** A living cell with more than three living neighbours dies.
4. **Reproduction:** A dead cell with exactly three living neighbours becomes alive.

These rules are applied to all cells at the same time when moving to the next generation.

## 3. Project Features

The application includes the following features:

- A 40 × 80 interactive grid.
- Clicking on cells to make them alive or dead.
- Starting and pausing the simulation.
- Moving forward one generation at a time.
- Generating random patterns.
- Changing the simulation speed.
- Fullscreen and windowed modes.
- A counter showing the current generation.
- A counter showing the number of living cells.
- A selection of 12 built-in patterns.
- Saving and loading patterns using JSON files.
- Resetting the generation counter.
- Clearing the entire grid.
- Keyboard shortcuts.

### Built-in Patterns

The application includes these 12 patterns:

1. Block
2. Beehive
3. Loaf
4. Boat
5. Blinker
6. Toad
7. Beacon
8. Glider
9. Lightweight Spaceship
10. R-Pentomino
11. Acorn
12. Gosper Glider Gun

### Population Statistics

I also added a separate statistics window to observe how the population changes during the simulation.

It displays:

- Current population.
- Highest population reached.
- Average population.
- Number of recorded samples.
- A graph showing population changes across generations.

The application keeps a maximum of 1,000 population samples.

## 4. Technologies Used

The project is written in Python and uses the following libraries:

| Library | Purpose |
|---|---|
| Tkinter | Creating the graphical interface |
| Tkinter Canvas | Drawing the grid and cells |
| Random | Generating random patterns |
| JSON | Saving and loading patterns |

These libraries are included in Python's standard library, so no additional Python packages are needed.

## 5. How to Run the Project

### Requirements

- Python 3 installed on your computer.
- Tkinter support.

### Running the Application

1. Download or clone the GitHub repository.
2. Open the project folder.
3. Open a terminal in that folder.
4. Run:

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

The application should open in fullscreen mode.

## 6. Controls and Keyboard Shortcuts

| Control | What it does |
|---|---|
| Start / Pause | Starts or pauses the simulation |
| Next Generation | Moves to the next generation |
| Random Pattern | Creates a random arrangement of cells |
| Save Pattern | Saves the current grid |
| Load Pattern | Opens a previously saved grid |
| Reset Generation | Resets the generation counter |
| Statistics | Opens the statistics window |
| Clear | Removes all living cells |

Keyboard shortcuts:

- Space: Start or pause.
- N: Next generation.
- R: Reset generation counter.
- C: Clear the grid.
- H: Open statistics.
- Ctrl + S: Save pattern.
- Ctrl + O: Load pattern.
- F11: Toggle fullscreen.
- Esc: Exit fullscreen.

## 7. How the Code Works

The program is divided into different sections to make it easier to understand and maintain.

Some of the main functions are:

- `count_neighbors()`: Counts the living cells around a selected cell.
- `next_generation()`: Applies the four rules and creates the next generation.
- `draw_cell()`: Changes the appearance of a cell.
- `draw_all_cells()`: Updates the complete grid.
- `run_simulation()`: Runs the simulation automatically.
- `toggle_simulation()`: Starts or pauses the simulation.
- `load_pattern()`: Loads one of the built-in patterns.
- `save_pattern()`: Saves the current grid and its history.
- `load_saved_pattern()`: Loads a saved grid.
- `update_statistics_window()`: Updates the population information and graph.

One important part of the implementation is that the program creates a new grid when calculating each generation. This prevents changes to one cell from affecting the calculations of other cells during the same generation.

## 8. Limitations

There are a few limitations in the current version:

- The grid has a fixed size of 40 rows and 80 columns.
- Cells outside the grid are not included in neighbour calculations.
- Cells do not move from one edge of the grid to the opposite edge.
- Saved patterns must use the same grid dimensions.
- Population history is limited to 1,000 samples.

## 9. Project Structure

The repository contains the following files:

```text
conways-game-of-life/
│
├── main.py
├── README.md
├── .gitignore
└── Conways_Game_of_Life_Final_Project_Report_Muhammad_Razeen_Saeed..pdf
```

## 10. External Code and AI Tools

ChatGPT was used during development to help with planning, understanding Python concepts, improving the code, adding features, and fixing errors.

The project uses Python's built-in libraries and does not depend on external datasets or APIs.

## 11. Student Information and Contribution

**Name:** Muhammad Razeen Saeed  
**Student Number:** 240201916  
**GitHub Username:** razeensaeedrs431-sys

This is an individual project. I worked on setting up the repository, developing the application, adding and testing its features, and preparing the final project documentation. I also used ChatGPT as an assistant during development to help me understand and improve the code.

## 12. Presentation Video






**Video Link:** To be added after recording the final presentation.
