# Conway's Game of Life

## Project Report

  Detail              Information
  ------------------- -----------------------------------
  Course              Programming with Python (SE307/1)
  Project / Section   SE307-52
  Student             Muhammad Razeen Saeed
  Student ID          240201916
  Instructor          Selma Güzel
  University          Üsküdar University
  Semester            Fall 2026

## Abstract

This project is a desktop version of Conway's Game of Life, made with
Python and Tkinter. It shows how a group of simple rules can create
changing patterns on a grid. Each cell can be alive or dead, and its
state changes according to the cells around it.

The application allows the user to edit the grid, choose built-in
patterns, run or pause the simulation, change its speed, and view
population statistics. It can also save and load patterns as JSON files.

## 1. Introduction

Conway's Game of Life is a cellular automaton. It does not need a player
to control each cell. Instead, the cells change automatically from one
generation to the next by following a fixed set of rules.

I chose this project to practise Python programming and to understand
how a simulation works. I also wanted to make the program easy to use,
so I created a graphical interface instead of using only text in the
terminal.

## 2. Project Objectives

The main objectives were:

-   To implement the four rules of Conway's Game of Life.
-   To display the cells in an interactive grid.
-   To let the user create patterns by clicking on cells.
-   To add ready-made patterns and random pattern generation.
-   To provide controls for starting, pausing, and stepping through the
    simulation.
-   To show population information and a graph.
-   To save and load patterns so they can be used again.

## 3. Rules of the Game

The simulation uses four rules:

1.  **Underpopulation:** A living cell with fewer than two living
    neighbours dies.
2.  **Survival:** A living cell with two or three living neighbours
    stays alive.
3.  **Overpopulation:** A living cell with more than three living
    neighbours dies.
4.  **Reproduction:** A dead cell with exactly three living neighbours
    becomes alive.

All cells are checked using the same previous generation. Their new
states are then displayed together. This is important because one cell's
new state must not affect the calculation of another cell in the same
generation.

## 4. Technologies and Development Environment

  Technology       Use in the project
  ---------------- -------------------------------------------------
  Python           Main programming language
  Tkinter          Main application window and graphical interface
  ttk              The pattern selection menu and themed widgets
  Tkinter Canvas   Drawing the grid, cells, and population graph
  random           Creating random cell arrangements
  json             Saving and loading patterns

The project was developed in Visual Studio Code. The required modules
are included with Python, so no additional third-party Python packages
are needed. Tkinter must be available in the Python installation.

## 5. Main Application Features

### 5.1 Interactive Grid

The application uses a grid with **40 rows and 80 columns**. Each cell
has one of two states:

-   **1:** Alive
-   **0:** Dead

The user can click a cell to change its state. The grid is centred
inside the application and adjusts when the window size changes.

### 5.2 Simulation Controls

The application includes buttons to:

-   Start or pause the simulation.
-   Move forward by one generation.
-   Create a random pattern.
-   Save the current pattern.
-   Load a saved pattern.
-   Reset the generation counter.
-   Open the statistics window.
-   Clear the grid.

### 5.3 Built-in Patterns

There are 12 patterns available in the selection menu:

1.  Block
2.  Beehive
3.  Loaf
4.  Boat
5.  Blinker
6.  Toad
7.  Beacon
8.  Glider
9.  Lightweight Spaceship
10. R-Pentomino
11. Acorn
12. Gosper Glider Gun

These patterns make it easier to see different types of behaviour
without drawing every cell manually.

### 5.4 Simulation Speed

The speed slider controls the delay between generations. It can be set
from **50 ms to 1,000 ms**, with a default value of **250 ms**. A
smaller delay makes the simulation faster.

### 5.5 Population Statistics

The Statistics window shows:

-   Current population.
-   Peak population reached.
-   Average population.
-   Number of recorded samples.
-   A line graph showing how the living-cell population changes over
    time.

The program keeps up to 1,000 population samples. Older samples are
removed when the limit is reached.

### 5.6 Fullscreen Mode

The application opens in fullscreen mode. The user can press F11 to
switch between fullscreen and windowed mode, or press Esc to leave
fullscreen mode.

### 5.7 Saving and Loading

The application saves patterns in JSON format. A saved file contains the
grid dimensions, current generation, cell states, and population
history.

When a file is loaded, the program checks its structure and values
before replacing the current grid. This helps prevent an invalid file
from damaging the current simulation.

## 6. How the Code Works

The source code is kept in one file, `main.py`. It is divided into
sections with comments so that the main parts of the program are easier
to find.

### 6.1 Storing the Grid

The grid is stored as a two-dimensional Python list. Each inner list
represents one row. A value of 1 represents a living cell, and 0
represents a dead cell.

### 6.2 Counting Neighbours

The `count_neighbors(row, col)` function checks the eight positions
around a cell. It counts how many of those positions contain living
cells.

The grid has fixed edges. Cells outside the grid are not counted, and
cells on opposite edges are not connected.

### 6.3 Creating the Next Generation

The `next_generation()` function applies the four game rules. It first
creates a new empty grid. It then checks every cell and writes its new
state into that grid.

After all cells have been checked, the new grid replaces the old one.
The generation counter and population history are updated, and the grid
is redrawn.

Using a separate new grid is important. If the program changed the
original grid while still checking it, later cells could receive
incorrect neighbour counts.

### 6.4 Drawing the Grid

The `redraw_grid()` function calculates the cell size and position when
the canvas changes size. The `draw_cell()` function updates one cell,
while `draw_all_cells()` redraws the complete grid.

### 6.5 Running the Simulation

The `toggle_simulation()` function starts or pauses the simulation. The
`run_simulation()` function uses Tkinter's `after()` method to schedule
the next generation.

This approach lets Tkinter continue responding to clicks and other
controls while the simulation is running.

### 6.6 Recording Population Statistics

The `current_population()` function counts the living cells. The
`record_population()` function stores the population value for the
current generation. The statistics functions use this history to
calculate the current, peak, and average population and to draw the
graph.

### 6.7 Working with Patterns

The `load_pattern()` function places a selected built-in pattern in the
grid. The `random_pattern()` function creates a new random arrangement.

The `save_pattern()` function writes the current data to a JSON file.
The `load_saved_pattern()` function reads the file and checks the saved
data before loading it.

## 7. Important Functions

  -----------------------------------------------------------------------
  Function                            Purpose
  ----------------------------------- -----------------------------------
  `count_neighbors()`                 Counts the living neighbours around
                                      a cell.

  `next_generation()`                 Applies the rules and calculates
                                      the next grid.

  `toggle_cell()`                     Changes a cell when the user clicks
                                      it.

  `run_simulation()`                  Schedules automatic generation
                                      updates.

  `toggle_simulation()`               Starts or pauses the simulation.

  `stop_simulation()`                 Stops the scheduled update.

  `load_pattern()`                    Loads a built-in pattern.

  `random_pattern()`                  Creates a random grid.

  `save_pattern()`                    Saves the grid and its history as
                                      JSON.

  `load_saved_pattern()`              Checks and loads a saved JSON file.

  `record_population()`               Stores population values for the
                                      statistics.

  `draw_population_chart()`           Draws the population history graph.
  -----------------------------------------------------------------------

## 8. Installation and Execution

### Requirements

-   Python 3.
-   Tkinter support in the Python installation.
-   Windows, macOS, or Linux with a graphical desktop.

No separate package installation is required.

### Run the Application

1.  Download or clone this repository.
2.  Open the project folder in Visual Studio Code or a terminal.
3.  Run the following command:

``` bash
python main.py
```

On Windows, this command can also be used:

``` powershell
py main.py
```

The application window should open in fullscreen mode.

## 9. Testing and Observations

During development, I checked that the application opens and displays
the grid, that the simulation can run and pause, and that built-in
patterns can be selected and displayed. I also opened the Statistics
window and checked that it shows population values and a graph while the
simulation is running.

The application was also run in fullscreen mode. The save and load
functions include checks for grid dimensions and cell values before
loading a saved pattern.

## 10. Limitations

The current version has a few limitations:

-   The grid has a fixed size of 40 rows and 80 columns.
-   The grid does not wrap around at its edges.
-   Cells outside the grid are not included in neighbour calculations.
-   A saved pattern must have the same grid dimensions as the
    application.
-   The population history keeps a maximum of 1,000 samples.

## 11. Conclusion

This project demonstrates how Conway's Game of Life can be implemented
with Python. It combines the simulation rules with a graphical interface
and gives the user several ways to interact with the grid.

While working on the project, I practised using lists, loops, functions,
conditions, event handling, and file operations. I also learned why each
generation must be calculated from the previous grid before the new
states are applied.

## 12. Student Contribution and Use of AI Tools

This is an individual project. I worked on the application, its
interface, the simulation features, testing, and the project
documentation.

ChatGPT was used as a support tool during development to help explain
Python concepts, discuss improvements, and troubleshoot errors. The code
is organised into commented sections, and I will explain the main rules,
functions, and program flow during the presentation.

## 13. References

1.  Gardner, Martin. "Mathematical Games: The fantastic combinations of
    John Conway's new solitaire game 'Life'." *Scientific American*,
    October 1970.
2.  Python Software Foundation. [Tkinter --- Python interface to
    Tcl/Tk](https://docs.python.org/3/library/tkinter.html).
3.  Python Software Foundation. [json --- JSON encoder and
    decoder](https://docs.python.org/3/library/json.html).
4.  Python Software Foundation. [random --- Generate pseudo-random
    numbers](https://docs.python.org/3/library/random.html).

## 14. Repository Structure

``` text
conways-game-of-life/
├── main.py       # Main Python application
├── README.md     # Project report and documentation
└── .gitignore
```

**GitHub repository:**
[razeensaeedrs431-sys/conways-game-of-life](https://github.com/razeensaeedrs431-sys/conways-game-of-life)

## 15. Presentation Video

The presentation video will be uploaded to Google Drive as requested by
the instructor. After uploading it, the sharing link will be added here.

**Google Drive video link:** [Watch My Final Presentation Video](https://drive.google.com/file/d/1RQVNi-O-iAYlI-FwBQCJO5Dq7qAljy_s/view?usp=sharing)
