#!/usr/bin/env python3
"""Plot a line graph in the terminal using ASCII characters. Stdlib only."""
import sys

def plot_line(values, height=12, width=60):
    """Plot a sequence of numbers as an ASCII line graph."""
    if len(values) < 2:
        return "Need at least 2 values to plot a line."
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1.0
    # Map each value to a column/row, interpolating between points.
    cols = []
    for i, v in enumerate(values):
        x = round(i / (len(values) - 1) * (width - 1))
        y = round((v - lo) / span * (height - 1))
        cols.append((x, y))
    grid = [[" " for _ in range(width)] for _ in range(height)]
    def put(x, y):
        grid[height - 1 - y][x] = "*"
    for (x0, y0), (x1, y1) in zip(cols, cols[1:]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            put(round(x0 + (x1 - x0) * s / steps), round(y0 + (y1 - y0) * s / steps))
    for x, y in cols:
        put(x, y)
    lines = ["".join(row) for row in grid]
    lines.append("-" * width)
    lines.append(f"min: {lo:g}   max: {hi:g}   points: {len(values)}")
    return "\n".join(lines)

DEMO = [3, 5, 4, 8, 7, 11, 9, 13, 12, 16, 15, 19]

def main():
    if "--demo" in sys.argv:
        print("Terminal Line Graph — Weekly Growth")
        print(plot_line(DEMO))
        return
    print("Terminal Line Graph")
    raw = input("Enter numbers separated by spaces or commas: ").strip()
    try:
        values = [float(x) for x in raw.replace(",", " ").split()]
    except ValueError:
        print("Error: please enter numbers only."); return
    print(plot_line(values))

if __name__ == "__main__":
    main()
