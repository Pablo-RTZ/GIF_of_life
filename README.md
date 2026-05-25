# README

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)](https://python.org)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE.md)

This repository contains gif-of-life, a utility to export Conway's Game of Life simulations as a gif. It started as a quick way to make a custom animation for my GitHub profile readme. It then evolved into a simple CLI tool, meant to make it quick and simple to export these simulations in a portable format. Conway's Game of Life is a computer program where the user defines an initial state, with cells in a grid being either dead or alive. Then, on each timestep, the following happen

- Any live cell with fewer than two live neighbours dies, as if by underpopulation.
- Any live cell with two or three live neighbours lives on to the next generation.
- Any live cell with more than three live neighbours dies, as if by overpopulation.
- Any dead cell with exactly three live neighbours becomes a live cell, as if by reproduction.

## Installation

Download or clone the repo, navigate to the directory in the terminal, and run `pip install .` to install the package. This will allow you to run the command on anywhere on the terminal. For development purposes, simply run

```bash
git clone https://github.com/Pablo-RTZ/GIF_of_life.git
cd GIF_of_life
pip install -e .
```

This way, modifications to the code will update automatically.

## Quick start

Simply modify the contents of `input.txt`, and run `gif-of-life`on your terminal. The finished gif of the Game of Life simulation starting from that seed can be found on the root of the repository (the folder created when cloning or downloading the repository). It is recommended to use a monospace font (or edit from a code editor, as they normally use monospace fonts by default), so characters line up to the grid. The program is meant to be used with ones "1" to denote alive cells, and "0" to denote dead cells. It won't however, break if other characters are inputed. However, it will only mark cells with ones as alive, so any other character will be equivalent to a zero.

Furthermore, running the command with either the `-h` or `--help` flags will display the docstrings for the program, specifying available arguments and usage. The following code block shows the inputted command, and the result shown through the terminal.

```bash
$ gif-of-life -h

usage: gif-of-life [-h] [--input-path INPUT_PATH] [--timesteps TIMESTEPS]
[--bounds MIN_X MAX_X MIN_Y MAX_Y] [--output-path OUTPUT_PATH]
[--multiplier MULTIPLIER]

Conway's Game of Life simulator

options:
  -h, --help            show this help message and exit
  --input-path INPUT_PATH
                        Path to input file
  --timesteps TIMESTEPS
                        Number of simulation steps
  --bounds MIN_X MAX_X MIN_Y MAX_Y
                        Grid bounds as 4 integers: min_x max_x min_y max_y
  --output-path OUTPUT_PATH
                        Output directory for frames and GIF
  --multiplier MULTIPLIER
                        Pixel multiplier per cell (default: 10)
```

## Syntax

While running the command without any argument works, for more detailed use, five different arguments are available, to specify the behavior of the program.

**Available Arguments:**

- **`--input-path INPUT_PATH`**: Path to input file containing the initial state. Both absolute and relative paths are supported. Defaults to `input.txt` in the current directory.

- **`--timesteps TIMESTEPS`**: Number of simulation steps to run. A sensible default is provided if not specified.

- **`--bounds MIN_X MAX_X MIN_Y MAX_Y`**: Grid bounds as 4 integers (min_x, max_x, min_y, max_y) measured from the top-left corner of the input.txt file. Size is calculated from the inputted file (plus some padding) if no value is given.

- **`--output-path OUTPUT_PATH`**: Output directory for frames and GIF. Both absolute and relative paths are supported. Defaults to the repository root if not specified.

- **`--multiplier MULTIPLIER`**: Pixel multiplier per cell, scales the size of each cell in the output image. Default is 10.

**Important Notes:**

- **Input character handling**: The program marks only `1` characters as alive cells. While it won't break if other characters are input, any characters that aren't `1` will be treated as `0` (dead cell).
- **Coordinate calculation**: Coordinates are calculated from the top-left corner of the input.txt file as the origin.
- **Path formats**: Both absolute (starting with `~/`) and relative paths are supported for `--input-path` and `--output-path` arguments.
- **Consecutive exports**: Running the command multiple times will overwrite the previously generated GIF in the output directory.
- **Grid computation**: The grid is computed entirely even if it's not rendered, ensuring accurate simulation regardless of visualization settings.

## Usage examples

**Random noise inputed:**

![Random Noise](/Assets/Random_noise.gif)

Note how by having the default bounds, the glider eventually scapes the rendered box. Several oscillator can also be quickly designed and simlated.

**Pulsar oscillator:**

![Pulsar oscillator](/Assets/Pulsar_oscillator.gif)

**Figure 8 oscillator:**

![Figure oscillator](/Assets/Figure8_oscillator.gif)

**Pentadecathlon oscillator:**

![Pentadecathlon oscillator](/Assets/Pentadecathlon_oscillator.gif)

## Possible expansions

This repository was meant to quickly export simulations, and make it fast to make small changes and iterate. However, the main limiation right now is the size being calculated from the input, and not from the simulation. A helper function that converts a simulation into a single frame of the correct size exists in the source code, but is currently unused. It would be pretty simple to, from the current source code, run the whole simulation, and render all the frames at the end taking the biggest size. This way, simulations would not be cropped regardless of inputed size.
