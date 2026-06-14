from collections import defaultdict
from PIL import Image
import numpy as np
import os

def parse_file(path):
    """
    Parse a file containing cell coordinates (marked with '1').
    
    Args:
        path: File path (can be absolute starting with ~ or relative)
        
    Returns:
        List of (row, col) tuples for cells marked with '1'
        
    Raises:
        FileNotFoundError: If the file does not exist
    """
    # Expand ~ to home directory for absolute paths
    if path.startswith('~'):
        file_path = os.path.expanduser(path)
    else:
        file_path = path
    
    # Check if file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    coords = []
    with open(file_path, "r") as file:
        data = file.readlines()
    
    for i, line in enumerate(data):
        for j, char in enumerate(line.strip()):
            if char == "1":
                coords.append((i, j))

    return coords

def simulation_step(alive_cells):
    """
    Execute one step of Conway's Game of Life simulation.
    
    Applies the following rules:
    - A live cell with 2 or 3 neighbors survives to the next generation
    - A dead cell with exactly 3 neighbors becomes alive
    - All other cells die or remain dead
    
    Args:
        alive_cells: List of (x, y) tuples representing currently alive cells
        
    Returns:
        List of (x, y) tuples representing alive cells in the next generation
    """
    
    neighbor_counts = defaultdict(int)

    for x, y in alive_cells:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                neighbor_counts[(x + dx, y + dy)] += 1

    alive_set = set(alive_cells)
    next_alive = []

    for cell, count in neighbor_counts.items():
        if cell in alive_set:
            # Survives with 2 or 3 neighbors
            if count in (2, 3):
                next_alive.append(cell)
        else:
            # Dead cell becomes alive with exactly 3 neighbors
            if count == 3:
                next_alive.append(cell)

    return next_alive

def list2array_pad(coords_list, padding):
    """
    Convert a list of (x,y) coordinate pairs into a 2D numpy array grid of 0/1 integers with specified padding. Currently unused, might be used on future improvements.
    
    Args:
        coords_list: List of (x,y) tuples representing alive cells
        padding: Integer specifying number of zeros to add along all sides
        
    Returns:
        2D numpy array with 1s at coordinate positions and 0s elsewhere
    """
    if not coords_list:
        # If empty list, return a small padded grid
        grid = np.zeros((2*padding, 2*padding), dtype=int)
        return grid
    
    # Find bounds of coordinates
    xs = [coord[0] for coord in coords_list]
    ys = [coord[1] for coord in coords_list]
    
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    
    # Create grid with padding
    height = max_x - min_x + 1 + 2*padding
    width = max_y - min_y + 1 + 2*padding
    
    grid = np.zeros((height, width), dtype=int)
    
    # Set cells to 1 at given coordinates
    for x, y in coords_list:
        grid[x - min_x + padding, y - min_y + padding] = 1
    
    return grid

def list2array_bounds(coords_list, bounds):
    """
    Convert a list of (x,y) coordinate pairs into a 2D numpy array grid of 0/1 integers.
    
    Args:
        coords_list: List of (x,y) tuples representing alive cells
        bounds: List of 4 integers [min_x, max_x, min_y, max_y] specifying the grid bounds
        
    Returns:
        2D numpy array with dimensions determined by bounds, with 1s at valid coordinate positions
    """
    min_x, max_x, min_y, max_y = bounds
    
    # Create grid based on bounds
    height = max_x - min_x + 1
    width = max_y - min_y + 1
    
    grid = np.zeros((height, width), dtype=int)
    
    # Set cells to 1 at given coordinates (only if within bounds)
    for x, y in coords_list:
        if min_x <= x <= max_x and min_y <= y <= max_y:
            grid[x - min_x, y - min_y] = 1
    
    return grid

def save_frame(grid, step, multiplier=4, output_path=None):
    """
    Save a grid frame as a PNG image.
    
    Args:
        grid: 2D numpy array with 0/1 integers
        step: Frame number for naming
        multiplier: Number of pixels per cell on each side (default: 4)
        output_path: Directory to save frames (default: repo Frames directory)
    """
    # Create path to Frames directory
    if output_path is None:
        frames_dir = os.path.join(os.path.dirname(__file__), '../../Frames')
        frames_dir = os.path.abspath(frames_dir)
    else:
        frames_dir = os.path.join(output_path, 'Frames')
        os.makedirs(frames_dir, exist_ok=True)
    
    # Create directory if it doesn't exist
    os.makedirs(frames_dir, exist_ok=True)
    
    # Scale grid by multiplier
    if multiplier > 1:
        scaled_grid = np.repeat(np.repeat(grid, multiplier, axis=0), multiplier, axis=1)
    else:
        scaled_grid = grid
    
    # Grid is 0/1 integers
    img_data = (scaled_grid * 255).astype('uint8')
    img = Image.fromarray(img_data, mode='L')
    
    # Save to frames directory
    frame_path = os.path.join(frames_dir, f'frame_{step:04d}.png')
    img.save(frame_path)