import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import random
import json

# ==================================================
# 1. APPLICATION SETTINGS
# ==================================================

# The board has 40 rows and 80 columns. A value of 1 means alive, and 0 means dead.
ROWS = 40
COLS = 80
SIMULATION_SPEED = 250
# Keep only the most recent 1,000 population measurements to control memory use.
MAX_HISTORY = 1000

BG_COLOR = "#F4F5F7"
WHITE = "#FFFFFF"
TEXT_COLOR = "#202938"
MUTED_COLOR = "#697586"
BORDER_COLOR = "#E0E4E9"
GRID_COLOR = "#DCE1E7"
LIVE_COLOR = "#263548"
ACCENT_COLOR = "#315EFB"
ACCENT_HOVER = "#244BD0"
GREEN_COLOR = "#268451"
RED_COLOR = "#C0392B"

# A two-dimensional list stores the state of every cell on the board.
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

generation = 0
running = False
after_id = None
is_fullscreen = True

population_history = [0]

cell_size = 1
grid_offset_x = 0
grid_offset_y = 0
last_canvas_size = None

statistics_window = None
stats_chart_canvas = None
stats_current_value = None
stats_peak_value = None
stats_average_value = None
stats_samples_value = None

# ==================================================
# 2. BUILT-IN PATTERNS
# ==================================================

# Each built-in pattern is defined by the positions of its living cells.
# load_pattern() places these relative positions onto the main grid.
PATTERNS = {
    "Block": [
        (0, 0), (0, 1),
        (1, 0), (1, 1)
    ],

    "Beehive": [
        (0, 1), (0, 2),
        (1, 0), (1, 3),
        (2, 1), (2, 2)
    ],

    "Loaf": [
        (0, 1), (0, 2),
        (1, 0), (1, 3),
        (2, 1), (2, 3),
        (3, 2)
    ],

    "Boat": [
        (0, 0), (0, 1),
        (1, 0), (1, 2),
        (2, 1)
    ],

    "Blinker": [
        (0, 0), (0, 1), (0, 2)
    ],

    "Toad": [
        (0, 1), (0, 2), (0, 3),
        (1, 0), (1, 1), (1, 2)
    ],

    "Beacon": [
        (0, 0), (0, 1),
        (1, 0), (1, 1),
        (2, 2), (2, 3),
        (3, 2), (3, 3)
    ],

    "Glider": [
        (0, 1),
        (1, 2),
        (2, 0), (2, 1), (2, 2)
    ],

    "Lightweight Spaceship": [
        (0, 1), (0, 4),
        (1, 0),
        (2, 0), (2, 4),
        (3, 0), (3, 1), (3, 2), (3, 3)
    ],

    "R-Pentomino": [
        (0, 1), (0, 2),
        (1, 0), (1, 1),
        (2, 1)
    ],

    "Acorn": [
        (0, 1),
        (1, 3),
        (2, 0), (2, 1),
        (2, 4), (2, 5), (2, 6)
    ],

    "Gosper Glider Gun": [
        (4, 0), (5, 0),
        (4, 1), (5, 1),
        (4, 10), (5, 10), (6, 10),
        (3, 11), (7, 11),
        (2, 12), (8, 12),
        (2, 13), (8, 13),
        (5, 14),
        (3, 15), (7, 15),
        (4, 16), (5, 16), (6, 16),
        (5, 17),
        (2, 20), (3, 20), (4, 20),
        (2, 21), (3, 21), (4, 21),
        (1, 22), (5, 22),
        (0, 24), (1, 24),
        (5, 24), (6, 24),
        (2, 34), (3, 34),
        (2, 35), (3, 35)
    ]
}

# ==================================================
# 3. MAIN WINDOW
# ==================================================

window = tk.Tk()

window.title("Conway's Game of Life | SE307-52")
window.configure(bg=BG_COLOR)

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window.attributes("-fullscreen", True)

# ==================================================
# 4. FULLSCREEN CONTROLS
# ==================================================

def enter_windowed_mode():

    global is_fullscreen

    is_fullscreen = False

    window.attributes("-fullscreen", False)
    window.state("normal")

    width = min(1100, screen_width - 40)
    height = min(850, screen_height - 60)

    x = (screen_width - width) // 2
    y = (screen_height - height) // 2

    window.geometry(f"{width}x{height}+{x}+{y}")


def toggle_fullscreen(event=None):

    global is_fullscreen

    if is_fullscreen:
        enter_windowed_mode()
    else:
        is_fullscreen = True
        window.attributes("-fullscreen", True)

    return "break"


def exit_fullscreen(event=None):

    if is_fullscreen:
        enter_windowed_mode()

    return "break"


window.bind_all("<F11>", toggle_fullscreen)
window.bind_all("<Escape>", exit_fullscreen)

# ==================================================
# 5. MAIN LAYOUT
# ==================================================

main_frame = tk.Frame(
    window,
    bg=BG_COLOR
)

main_frame.pack(
    fill=tk.BOTH,
    expand=True,
    padx=26,
    pady=12
)

# ==================================================
# 6. HEADER
# ==================================================

header = tk.Frame(
    main_frame,
    bg=BG_COLOR
)

header.pack(fill=tk.X)

tk.Label(
    header,
    text="Conway's Game of Life",
    font=("Segoe UI", 23, "bold"),
    fg=TEXT_COLOR,
    bg=BG_COLOR
).pack(anchor="w")

tk.Label(
    header,
    text="A cellular automaton simulation",
    font=("Segoe UI", 10),
    fg=MUTED_COLOR,
    bg=BG_COLOR
).pack(anchor="w", pady=(2, 0))

# ==================================================
# 7. STATISTICS
# ==================================================

stats_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    highlightbackground=BORDER_COLOR,
    highlightthickness=1
)

stats_frame.pack(
    fill=tk.X,
    pady=(12, 0)
)


def create_stat(parent, heading, initial_value):

    container = tk.Frame(
        parent,
        bg=WHITE
    )

    container.pack(
        side=tk.LEFT,
        fill=tk.BOTH,
        expand=True,
        padx=18,
        pady=8
    )

    tk.Label(
        container,
        text=heading.upper(),
        font=("Segoe UI", 8),
        fg=MUTED_COLOR,
        bg=WHITE
    ).pack(anchor="w")

    value_label = tk.Label(
        container,
        text=initial_value,
        font=("Segoe UI", 16, "bold"),
        fg=TEXT_COLOR,
        bg=WHITE
    )

    value_label.pack(anchor="w")

    return value_label


generation_value = create_stat(
    stats_frame,
    "Generation",
    "0"
)

tk.Frame(
    stats_frame,
    bg=BORDER_COLOR,
    width=1
).pack(side=tk.LEFT, fill=tk.Y, pady=10)

live_value = create_stat(
    stats_frame,
    "Living cells",
    "0"
)

tk.Frame(
    stats_frame,
    bg=BORDER_COLOR,
    width=1
).pack(side=tk.LEFT, fill=tk.Y, pady=10)

status_value = create_stat(
    stats_frame,
    "Status",
    "Paused"
)

# ==================================================
# 8. RESPONSIVE GRID
# ==================================================

grid_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=8,
    pady=8,
    highlightbackground=BORDER_COLOR,
    highlightthickness=1
)

grid_frame.pack(
    fill=tk.BOTH,
    expand=True,
    pady=(14, 10)
)

canvas = tk.Canvas(
    grid_frame,
    bg=WHITE,
    highlightthickness=0,
    cursor="crosshair"
)

canvas.pack(
    fill=tk.BOTH,
    expand=True
)

cell_rectangles = [
    [None for _ in range(COLS)]
    for _ in range(ROWS)
]


# Rebuild the visible cells when the canvas size changes. This keeps the
# board centred and makes it fit both fullscreen and windowed modes.
def redraw_grid(event=None):

    global cell_size
    global grid_offset_x, grid_offset_y
    global last_canvas_size

    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()

    if canvas_width < 2 or canvas_height < 2:
        return

    current_size = (canvas_width, canvas_height)

    if current_size == last_canvas_size:
        return

    last_canvas_size = current_size

    cell_size = min(
        canvas_width / COLS,
        canvas_height / ROWS
    )

    board_width = cell_size * COLS
    board_height = cell_size * ROWS

    grid_offset_x = (canvas_width - board_width) / 2
    grid_offset_y = (canvas_height - board_height) / 2

    canvas.delete("all")

    for row in range(ROWS):

        for col in range(COLS):

            x1 = grid_offset_x + col * cell_size
            y1 = grid_offset_y + row * cell_size

            x2 = x1 + cell_size
            y2 = y1 + cell_size

            color = LIVE_COLOR if grid[row][col] else WHITE

            cell_rectangles[row][col] = canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline=GRID_COLOR,
                width=1
            )


canvas.bind("<Configure>", redraw_grid)

# ==================================================
# 9. DRAW CELLS
# ==================================================

def draw_cell(row, col):

    rectangle_id = cell_rectangles[row][col]

    if rectangle_id is None:
        return

    color = LIVE_COLOR if grid[row][col] else WHITE

    canvas.itemconfig(
        rectangle_id,
        fill=color
    )


def draw_all_cells():

    for row in range(ROWS):

        for col in range(COLS):

            draw_cell(row, col)

# ==================================================
# 10. POPULATION HISTORY
# ==================================================

# Because living cells are stored as 1, adding all cell values gives the
# current number of living cells.
def current_population():

    return sum(sum(row) for row in grid)


# append=True records a new generation; append=False updates the current
# sample after a manual edit without increasing the generation count.
def record_population(append=False):

    live_count = current_population()

    if append:
        population_history.append(live_count)
    else:
        if population_history:
            population_history[-1] = live_count
        else:
            population_history.append(live_count)

    if len(population_history) > MAX_HISTORY:
        population_history.pop(0)


def reset_population_history():

    global population_history

    population_history = [current_population()]

# ==================================================
# 11. STATISTICS WINDOW
# ==================================================

def draw_population_chart(event=None):

    if stats_chart_canvas is None:
        return

    if not stats_chart_canvas.winfo_exists():
        return

    chart = stats_chart_canvas

    width = chart.winfo_width()
    height = chart.winfo_height()

    if width < 100 or height < 100:
        return

    chart.delete("all")

    left = 65
    right = width - 25
    top = 25
    bottom = height - 45

    if right <= left or bottom <= top:
        return

    values = population_history[:]

    if not values:
        values = [0]

    maximum = max(max(values), 1)

    # Horizontal grid lines

    for i in range(5):

        y = bottom - (i / 4) * (bottom - top)

        chart.create_line(
            left, y, right, y,
            fill=BORDER_COLOR
        )

        value = int(maximum * i / 4)

        chart.create_text(
            left - 12,
            y,
            text=str(value),
            anchor="e",
            fill=MUTED_COLOR,
            font=("Segoe UI", 8)
        )

    # Chart axes

    chart.create_line(
        left, top, left, bottom,
        fill=MUTED_COLOR,
        width=1
    )

    chart.create_line(
        left, bottom, right, bottom,
        fill=MUTED_COLOR,
        width=1
    )

    # Chart labels

    chart.create_text(
        (left + right) / 2,
        height - 12,
        text="Recorded generations",
        fill=MUTED_COLOR,
        font=("Segoe UI", 9)
    )

    chart.create_text(
        15,
        (top + bottom) / 2,
        text="Cells",
        fill=MUTED_COLOR,
        font=("Segoe UI", 9),
        angle=90
    )

    # Population graph

    points = []

    for i, value in enumerate(values):

        if len(values) == 1:
            x = (left + right) / 2
        else:
            x = left + (
                i / (len(values) - 1)
            ) * (right - left)

        y = bottom - (
            value / maximum
        ) * (bottom - top)

        points.extend([x, y])

    if len(points) >= 4:

        chart.create_line(
            *points,
            fill=ACCENT_COLOR,
            width=2,
            smooth=False
        )

    # Show points for shorter histories

    if len(values) <= 80:

        for i in range(len(values)):

            x = points[i * 2]
            y = points[i * 2 + 1]

            chart.create_oval(
                x - 3,
                y - 3,
                x + 3,
                y + 3,
                fill=ACCENT_COLOR,
                outline=WHITE
            )

    # Start and end labels

    first_generation = max(
        0,
        generation - len(values) + 1
    )

    chart.create_text(
        left,
        bottom + 17,
        text=str(first_generation),
        anchor="center",
        fill=MUTED_COLOR,
        font=("Segoe UI", 8)
    )

    chart.create_text(
        right,
        bottom + 17,
        text=str(generation),
        anchor="center",
        fill=MUTED_COLOR,
        font=("Segoe UI", 8)
    )


# Show the current population and summarize the recorded history.
# Peak and average use the retained history (at most 1,000 samples).
def update_statistics_window():

    if statistics_window is None:
        return

    if not statistics_window.winfo_exists():
        return

    values = population_history[:]

    if not values:
        values = [0]

    current = current_population()
    peak = max(values)
    average = sum(values) / len(values)

    stats_current_value.config(text=str(current))
    stats_peak_value.config(text=str(peak))
    stats_average_value.config(text=f"{average:.1f}")
    stats_samples_value.config(text=str(len(values)))

    draw_population_chart()


def close_statistics():

    global statistics_window
    global stats_chart_canvas
    global stats_current_value
    global stats_peak_value
    global stats_average_value
    global stats_samples_value

    if statistics_window is not None:
        statistics_window.destroy()

    statistics_window = None
    stats_chart_canvas = None
    stats_current_value = None
    stats_peak_value = None
    stats_average_value = None
    stats_samples_value = None


def open_statistics():

    global statistics_window
    global stats_chart_canvas
    global stats_current_value
    global stats_peak_value
    global stats_average_value
    global stats_samples_value

    if statistics_window is not None:

        if statistics_window.winfo_exists():
            statistics_window.lift()
            statistics_window.focus_force()
            return

    statistics_window = tk.Toplevel(window)

    statistics_window.title("Population Statistics")
    statistics_window.geometry("850x530")
    statistics_window.minsize(650, 420)
    statistics_window.configure(bg=BG_COLOR)

    statistics_window.protocol(
        "WM_DELETE_WINDOW",
        close_statistics
    )

    # Header

    tk.Label(
        statistics_window,
        text="Population Statistics",
        font=("Segoe UI", 20, "bold"),
        bg=BG_COLOR,
        fg=TEXT_COLOR
    ).pack(anchor="w", padx=22, pady=(18, 2))

    tk.Label(
        statistics_window,
        text="Living cell population across generations",
        font=("Segoe UI", 9),
        bg=BG_COLOR,
        fg=MUTED_COLOR
    ).pack(anchor="w", padx=22)

    # Summary cards

    cards_frame = tk.Frame(
        statistics_window,
        bg=BG_COLOR
    )

    cards_frame.pack(
        fill=tk.X,
        padx=18,
        pady=18
    )

    def create_history_card(title, color):

        card = tk.Frame(
            cards_frame,
            bg=WHITE,
            highlightbackground=BORDER_COLOR,
            highlightthickness=1
        )

        card.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=4
        )

        tk.Label(
            card,
            text=title.upper(),
            font=("Segoe UI", 8),
            bg=WHITE,
            fg=MUTED_COLOR
        ).pack(anchor="w", padx=12, pady=(12, 3))

        value = tk.Label(
            card,
            text="0",
            font=("Segoe UI", 19, "bold"),
            bg=WHITE,
            fg=color
        )

        value.pack(anchor="w", padx=12, pady=(0, 12))

        return value

    stats_current_value = create_history_card(
        "Current population",
        ACCENT_COLOR
    )

    stats_peak_value = create_history_card(
        "Peak population",
        GREEN_COLOR
    )

    stats_average_value = create_history_card(
        "Average population",
        TEXT_COLOR
    )

    stats_samples_value = create_history_card(
        "Recorded samples",
        TEXT_COLOR
    )

    # Graph container

    graph_frame = tk.Frame(
        statistics_window,
        bg=WHITE,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1
    )

    graph_frame.pack(
        fill=tk.BOTH,
        expand=True,
        padx=22,
        pady=(0, 18)
    )

    tk.Label(
        graph_frame,
        text="POPULATION HISTORY",
        font=("Segoe UI", 9, "bold"),
        bg=WHITE,
        fg=MUTED_COLOR
    ).pack(anchor="w", padx=14, pady=(12, 0))

    stats_chart_canvas = tk.Canvas(
        graph_frame,
        bg=WHITE,
        highlightthickness=0
    )

    stats_chart_canvas.pack(
        fill=tk.BOTH,
        expand=True,
        padx=10,
        pady=8
    )

    stats_chart_canvas.bind(
        "<Configure>",
        draw_population_chart
    )

    update_statistics_window()

# ==================================================
# 12. UPDATE MAIN STATISTICS
# ==================================================

def update_stats():

    live_count = current_population()

    generation_value.config(
        text=str(generation)
    )

    live_value.config(
        text=str(live_count)
    )

    if running:

        status_value.config(
            text="Running",
            fg=GREEN_COLOR
        )

    else:

        status_value.config(
            text="Paused",
            fg=TEXT_COLOR
        )

    update_statistics_window()

# ==================================================
# 13. MOUSE INTERACTION
# ==================================================

# Convert a mouse click into a row and column, then switch that cell
# between alive and dead. Editing is disabled while the board is running.
def toggle_cell(event):

    if running or cell_size <= 0:
        return

    x = event.x - grid_offset_x
    y = event.y - grid_offset_y

    if x < 0 or y < 0:
        return

    col = int(x // cell_size)
    row = int(y // cell_size)

    if 0 <= row < ROWS and 0 <= col < COLS:

        grid[row][col] = 1 - grid[row][col]

        pattern_var.set("Custom pattern")

        draw_cell(row, col)

        record_population()
        update_stats()


canvas.bind("<Button-1>", toggle_cell)

# ==================================================
# 14. COUNT NEIGHBOURS
# ==================================================

# Look at the eight positions around this cell. The min/max limits stop
# the search at the edges; opposite sides of the board are not connected.
def count_neighbors(row, col):

    neighbors = 0

    for r in range(
        max(0, row - 1),
        min(ROWS, row + 2)
    ):

        for c in range(
            max(0, col - 1),
            min(COLS, col + 2)
        ):

            if r == row and c == col:
                continue

            neighbors += grid[r][c]

    return neighbors

# ==================================================
# 15. NEXT GENERATION
# ==================================================

# Calculate all new cell states from the OLD grid before changing anything.
# Updating cells one by one in the old grid would give incorrect results.
def next_generation():

    global grid, generation

    new_grid = [
        [0 for _ in range(COLS)]
        for _ in range(ROWS)
    ]

    for row in range(ROWS):

        for col in range(COLS):

            neighbors = count_neighbors(row, col)

            if grid[row][col] == 1:

                if neighbors == 2 or neighbors == 3:
                    new_grid[row][col] = 1

            else:

                if neighbors == 3:
                    new_grid[row][col] = 1

    # Replace the old board only after every cell has been evaluated.
    grid = new_grid

    generation += 1

    record_population(append=True)

    draw_all_cells()
    update_stats()


def step_generation():

    if not running:
        next_generation()

# ==================================================
# 16. STOP SIMULATION
# ==================================================

# Cancel the waiting Tkinter callback so the simulation really stops
# when the user pauses, clears the grid, or loads a different pattern.
def stop_simulation():

    global running, after_id

    running = False

    if after_id is not None:

        try:
            window.after_cancel(after_id)
        except tk.TclError:
            pass

        after_id = None

    start_button.config(
        text="Start",
        bg=ACCENT_COLOR,
        activebackground=ACCENT_HOVER
    )

    next_button.config(
        state=tk.NORMAL
    )

    update_stats()

# ==================================================
# 17. AUTOMATIC SIMULATION
# ==================================================

# Tkinter after() schedules the next update without freezing the interface.
# The speed slider controls the delay (in milliseconds) between generations.
def run_simulation():

    global after_id

    if not running:
        return

    after_id = None

    next_generation()

    if running:

        after_id = window.after(
            speed_var.get(),
            run_simulation
        )

# ==================================================
# 18. START / PAUSE
# ==================================================

def toggle_simulation():

    global running

    if running:

        stop_simulation()

    else:

        running = True

        start_button.config(
            text="Pause",
            bg=GREEN_COLOR,
            activebackground="#1D6B40"
        )

        next_button.config(
            state=tk.DISABLED
        )

        update_stats()

        run_simulation()

# ==================================================
# 19. CLEAR GRID
# ==================================================

def clear_grid():

    global grid, generation

    stop_simulation()

    grid = [
        [0 for _ in range(COLS)]
        for _ in range(ROWS)
    ]

    generation = 0

    pattern_var.set("Choose a pattern")

    reset_population_history()

    draw_all_cells()
    update_stats()

# ==================================================
# 20. RESET GENERATION
# ==================================================

def reset_generation():

    global generation

    stop_simulation()

    generation = 0

    reset_population_history()

    update_stats()

# ==================================================
# 21. RANDOM PATTERN
# ==================================================

# Start with a fresh grid. Each cell has a 28% chance of being alive.
def random_pattern():

    global grid, generation

    stop_simulation()

    grid = [
        [
            1 if random.random() < 0.28 else 0
            for _ in range(COLS)
        ]
        for _ in range(ROWS)
    ]

    generation = 0

    pattern_var.set("Choose a pattern")

    reset_population_history()

    draw_all_cells()
    update_stats()

# ==================================================
# 22. LOAD BUILT-IN PATTERN
# ==================================================

def load_pattern(event=None):

    global grid, generation

    selected = pattern_var.get()

    if selected not in PATTERNS:
        return

    stop_simulation()

    grid = [
        [0 for _ in range(COLS)]
        for _ in range(ROWS)
    ]

    cells = PATTERNS[selected]

    min_row = min(r for r, c in cells)
    max_row = max(r for r, c in cells)

    min_col = min(c for r, c in cells)
    max_col = max(c for r, c in cells)

    pattern_height = max_row - min_row + 1
    pattern_width = max_col - min_col + 1

    start_row = (ROWS - pattern_height) // 2

    if selected == "Gosper Glider Gun":
        start_col = 3
    else:
        start_col = (COLS - pattern_width) // 2

    for row, col in cells:

        target_row = start_row + row - min_row
        target_col = start_col + col - min_col

        if 0 <= target_row < ROWS and 0 <= target_col < COLS:

            grid[target_row][target_col] = 1

    generation = 0

    reset_population_history()

    draw_all_cells()
    update_stats()

# ==================================================
# 23. SAVE PATTERN AND HISTORY
# ==================================================

# Store the grid and its history as a readable JSON file, so a user can
# restore the same simulation later.
def save_pattern():

    file_path = filedialog.asksaveasfilename(
        title="Save Game of Life pattern",
        defaultextension=".json",
        filetypes=[
            ("JSON pattern", "*.json"),
            ("All files", "*.*")
        ],
        initialfile="my_pattern.json"
    )

    if not file_path:
        return

    pattern_data = {
        "rows": ROWS,
        "cols": COLS,
        "generation": generation,
        "grid": grid,
        "population_history": population_history
    }

    try:

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(pattern_data, file, indent=4)

        messagebox.showinfo(
            "Pattern saved",
            "Your pattern and population history were saved successfully."
        )

    except OSError as error:

        messagebox.showerror(
            "Save failed",
            f"Could not save the pattern.\n\n{error}"
        )

# ==================================================
# 24. LOAD SAVED PATTERN AND HISTORY
# ==================================================

# Validate the JSON contents before changing the existing board. The
# saved dimensions must match 40 x 80 and each cell must be integer 0 or 1.
def load_saved_pattern():

    global grid, generation, population_history

    file_path = filedialog.askopenfilename(
        title="Load Game of Life pattern",
        filetypes=[
            ("JSON pattern", "*.json"),
            ("All files", "*.*")
        ]
    )

    if not file_path:
        return

    try:

        with open(file_path, "r", encoding="utf-8") as file:
            pattern_data = json.load(file)

        if not isinstance(pattern_data, dict):
            raise ValueError("Invalid pattern file.")

        if (
            pattern_data.get("rows") != ROWS
            or pattern_data.get("cols") != COLS
        ):
            raise ValueError(
                f"This file must contain a {ROWS} x {COLS} grid."
            )

        loaded_grid = pattern_data.get("grid")

        if not isinstance(loaded_grid, list) or len(loaded_grid) != ROWS:
            raise ValueError("Invalid number of rows.")

        for row in loaded_grid:

            if not isinstance(row, list) or len(row) != COLS:
                raise ValueError("Invalid number of columns.")

            if any(
                type(cell) is not int or cell not in (0, 1)
                for cell in row
            ):
                raise ValueError("Cells must contain only integer values 0 or 1.")

        saved_generation = pattern_data.get("generation", 0)

        if type(saved_generation) is not int or saved_generation < 0:
            raise ValueError("Invalid generation number.")

        loaded_history = pattern_data.get(
            "population_history",
            [sum(sum(row) for row in loaded_grid)]
        )

        if (
            not isinstance(loaded_history, list)
            or not loaded_history
            or any(
                type(value) is not int
                or value < 0
                or value > ROWS * COLS
                for value in loaded_history
            )
        ):
            raise ValueError("Invalid population history.")

        live_count = sum(sum(row) for row in loaded_grid)

        stop_simulation()

        grid = [row[:] for row in loaded_grid]
        generation = saved_generation
        population_history = loaded_history[:]

        population_history[-1] = live_count

        if len(population_history) > MAX_HISTORY:
            population_history = population_history[-MAX_HISTORY:]

        pattern_var.set("Custom pattern")

        draw_all_cells()
        update_stats()

        messagebox.showinfo(
            "Pattern loaded",
            "Pattern and population history loaded successfully."
        )

    except (OSError, json.JSONDecodeError, ValueError, TypeError) as error:

        messagebox.showerror(
            "Load failed",
            f"Could not load this pattern.\n\n{error}"
        )

# ==================================================
# 25. SPEED CONTROL
# ==================================================

speed_var = tk.IntVar(
    value=SIMULATION_SPEED
)


def update_speed_label(value):

    speed_label.config(
        text=f"{int(float(value))} ms"
    )

# ==================================================
# 26. CONTROL BUTTONS
# ==================================================

controls_frame = tk.Frame(
    main_frame,
    bg=BG_COLOR
)

controls_frame.pack(pady=(0, 8))


def create_button(
    parent,
    text,
    command,
    background,
    foreground=WHITE,
    hover=None
):

    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 9, "bold"),
        bg=background,
        fg=foreground,
        activebackground=hover or background,
        activeforeground=foreground,
        relief=tk.FLAT,
        bd=0,
        padx=11,
        pady=9,
        cursor="hand2"
    )


start_button = create_button(
    controls_frame,
    "Start",
    toggle_simulation,
    ACCENT_COLOR,
    hover=ACCENT_HOVER
)

start_button.pack(side=tk.LEFT, padx=3)


next_button = create_button(
    controls_frame,
    "Next generation",
    step_generation,
    "#E8ECF2",
    TEXT_COLOR
)

next_button.pack(side=tk.LEFT, padx=3)


random_button = create_button(
    controls_frame,
    "Random pattern",
    random_pattern,
    "#E8ECF2",
    TEXT_COLOR
)

random_button.pack(side=tk.LEFT, padx=3)


save_button = create_button(
    controls_frame,
    "Save pattern",
    save_pattern,
    "#E8ECF2",
    TEXT_COLOR
)

save_button.pack(side=tk.LEFT, padx=3)


load_button = create_button(
    controls_frame,
    "Load pattern",
    load_saved_pattern,
    "#E8ECF2",
    TEXT_COLOR
)

load_button.pack(side=tk.LEFT, padx=3)


reset_button = create_button(
    controls_frame,
    "Reset generation",
    reset_generation,
    "#E8ECF2",
    TEXT_COLOR
)

reset_button.pack(side=tk.LEFT, padx=3)


statistics_button = create_button(
    controls_frame,
    "Statistics",
    open_statistics,
    "#E8ECF2",
    TEXT_COLOR
)

statistics_button.pack(side=tk.LEFT, padx=3)


clear_button = create_button(
    controls_frame,
    "Clear",
    clear_grid,
    "#F8E8E8",
    RED_COLOR
)

clear_button.pack(side=tk.LEFT, padx=3)

# ==================================================
# 27. PATTERN SELECTOR
# ==================================================

options_frame = tk.Frame(
    main_frame,
    bg=BG_COLOR
)

options_frame.pack(
    fill=tk.X,
    pady=(0, 5)
)

pattern_frame = tk.Frame(
    options_frame,
    bg=BG_COLOR
)

pattern_frame.pack(
    side=tk.LEFT,
    padx=(8, 0)
)

tk.Label(
    pattern_frame,
    text="PATTERN",
    font=("Segoe UI", 8, "bold"),
    fg=MUTED_COLOR,
    bg=BG_COLOR
).pack(anchor="w")

pattern_var = tk.StringVar(
    value="Choose a pattern"
)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TCombobox",
    padding=5,
    fieldbackground=WHITE,
    background=WHITE,
    foreground=TEXT_COLOR
)

style.map(
    "TCombobox",
    fieldbackground=[("readonly", WHITE)],
    foreground=[("readonly", TEXT_COLOR)]
)

pattern_menu = ttk.Combobox(
    pattern_frame,
    textvariable=pattern_var,
    values=[
        "Choose a pattern",
        "Block",
        "Beehive",
        "Loaf",
        "Boat",
        "Blinker",
        "Toad",
        "Beacon",
        "Glider",
        "Lightweight Spaceship",
        "R-Pentomino",
        "Acorn",
        "Gosper Glider Gun"
    ],
    state="readonly",
    width=24
)

pattern_menu.pack(pady=(4, 0))

pattern_menu.bind(
    "<<ComboboxSelected>>",
    load_pattern
)

# ==================================================
# 28. SPEED SLIDER
# ==================================================

speed_frame = tk.Frame(
    options_frame,
    bg=BG_COLOR
)

speed_frame.pack(
    side=tk.RIGHT,
    padx=(0, 8)
)

speed_header = tk.Frame(
    speed_frame,
    bg=BG_COLOR
)

speed_header.pack(fill=tk.X)

tk.Label(
    speed_header,
    text="SIMULATION SPEED",
    font=("Segoe UI", 8, "bold"),
    fg=MUTED_COLOR,
    bg=BG_COLOR
).pack(side=tk.LEFT)

speed_label = tk.Label(
    speed_header,
    text=f"{SIMULATION_SPEED} ms",
    font=("Segoe UI", 8),
    fg=TEXT_COLOR,
    bg=BG_COLOR
)

speed_label.pack(side=tk.RIGHT)

speed_scale = tk.Scale(
    speed_frame,
    from_=50,
    to=1000,
    resolution=50,
    orient=tk.HORIZONTAL,
    variable=speed_var,
    command=update_speed_label,
    showvalue=False,
    length=190,
    bg=BG_COLOR,
    fg=TEXT_COLOR,
    troughcolor="#DCE2EA",
    activebackground=ACCENT_COLOR,
    highlightthickness=0,
    bd=0,
    sliderrelief=tk.FLAT
)

speed_scale.pack()

# ==================================================
# 29. FOOTER
# ==================================================

footer = tk.Frame(
    main_frame,
    bg=BG_COLOR
)

footer.pack(
    fill=tk.X,
    pady=(5, 0)
)

tk.Label(
    footer,
    text=(
        "Click cells to edit  |  Space: Start/Pause  |  "
        "N: Next generation  |  R: Reset count  |  "
        "C: Clear  |  H: Statistics  |  "
        "Ctrl+S: Save  |  Ctrl+O: Load  |  "
        "F11: Fullscreen  |  Esc: Exit fullscreen"
    ),
    font=("Segoe UI", 8),
    fg=MUTED_COLOR,
    bg=BG_COLOR
).pack(anchor="center")

# ==================================================
# 30. KEYBOARD SHORTCUTS
# ==================================================

def shortcut_space(event=None):

    toggle_simulation()
    return "break"


def shortcut_next(event=None):

    step_generation()
    return "break"


def shortcut_reset(event=None):

    reset_generation()
    return "break"


def shortcut_clear(event=None):

    clear_grid()
    return "break"


def shortcut_statistics(event=None):

    open_statistics()
    return "break"


def shortcut_save(event=None):

    save_pattern()
    return "break"


def shortcut_load(event=None):

    load_saved_pattern()
    return "break"


window.bind_all("<space>", shortcut_space)

window.bind_all("<n>", shortcut_next)
window.bind_all("<N>", shortcut_next)

window.bind_all("<r>", shortcut_reset)
window.bind_all("<R>", shortcut_reset)

window.bind_all("<c>", shortcut_clear)
window.bind_all("<C>", shortcut_clear)

window.bind_all("<h>", shortcut_statistics)
window.bind_all("<H>", shortcut_statistics)

window.bind_all("<Control-s>", shortcut_save)
window.bind_all("<Control-o>", shortcut_load)

# ==================================================
# 31. CLOSE APPLICATION
# ==================================================

def close_application():

    stop_simulation()
    window.destroy()


window.protocol(
    "WM_DELETE_WINDOW",
    close_application
)

# ==================================================
# 32. INITIALIZE APPLICATION
# ==================================================

update_stats()

window.after(100, redraw_grid)

window.mainloop()



