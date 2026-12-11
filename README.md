# Terminal Line Graph

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Terminal](https://img.shields.io/badge/Terminal-CLI-black.svg)]()

Plot any series of numbers as a smooth ASCII line graph in the terminal — great for spotting trends at a glance.

## Features

- ASCII line graph with interpolated points between values
- Auto-scaled axes with min/max labels
- Works with any comma- or space-separated numbers
- Built-in `--demo` mode with sample data

## How to Run

```bash
python3 terminal_line_graph.py
```

Run the built-in demo (no input needed):

```bash
python3 terminal_line_graph.py --demo
```

Requires Python 3.8+ and only the standard library — no extra packages to install.

## Example Output

```
                                                           *
                                              *
                                 *
                    *
       *
  *
------------------------------------------------------------
min: 3   max: 19   points: 12
```

## Author

**Shabd Vyas** — Junior AI Engineer
