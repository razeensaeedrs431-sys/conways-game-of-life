# Conway's Game of Life

**Course:** SE307 – Software Engineering
**Topic Code:** SE307-52
**Project Type:** Individual Project

## 1. Student Information

- **Full Name:** Muhammad Razeen Saeed
- **Student Number:** 240201916
- **GitHub Username:** razeensaeedrs431-sys

## 2. Project Overview

Conway's Game of Life is a cellular automaton created by mathematician John Conway. It is a simulation in which cells on a two-dimensional grid evolve over generations according to four simple rules.

The aim of this project is to develop a Python application that simulates these rules and provides a graphical interface for users to interact with the grid.

## 3. Simulation Rules

The simulation follows four rules:

1. Underpopulation: A living cell with fewer than two living neighbours dies.
2. Survival: A living cell with two or three living neighbours survives.
3. Overpopulation: A living cell with more than three living neighbours dies.
4. Reproduction: A dead cell with exactly three living neighbours becomes alive.

## 4. Planned Features

- Display an interactive grid.
- Activate and deactivate cells using mouse clicks.
- Start and pause the simulation.
- Clear the grid.
- Generate random cell patterns.
- Display the current generation.

## 5. Technologies

- Python 3
- Tkinter for the graphical user interface.

## 6. Data Sources

No external datasets or APIs are required. Cell states will be generated and managed within the application.

## 7. Installation and Execution

The application will use Python 3 and Tkinter.

Execution instructions will be finalized after implementation and testing.

## 8. Project Structure

```text
conways-game-of-life/
├── main.py
├── README.md
└── .gitignore```
