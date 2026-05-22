import os
import argparse
from PIL import Image
from .functions import parse_file, simulation_step, list2array_bounds, save_frame

def main():
    """
    Run Conway's Game of Life simulation and generate a GIF.
    
    Args:
        input_path: Path to input file with initial cell configuration (default: "input.txt")
        timesteps: Number of simulation steps to run (default: 100)
        bounds: List of [min_x, max_x, min_y, max_y] for the grid. 
                If None, calculated from input coordinates with padding
        output_path: Directory to save output files (default: repo root)
        multiplier: Pixel multiplier per cell
    """

    arg_parser = argparse.ArgumentParser(description="Conway's Game of Life simulator")

    arg_parser.add_argument("--input-path", default="input.txt", help="Path to input file")
    arg_parser.add_argument("--timesteps", type=int, default=100, help="Number of simulation steps")
    arg_parser.add_argument("--bounds", type=int, nargs=4, metavar=("MIN_X", "MAX_X", "MIN_Y", "MAX_Y"),
                            help="Grid bounds as 4 integers: min_x max_x min_y max_y")
    arg_parser.add_argument("--output-path", help="Output directory for frames and GIF")
    arg_parser.add_argument("--multiplier", type=int, default=10, help="Pixel multiplier per cell (default: 10)")

    args = arg_parser.parse_args()

    # Parse input file
    alive_cells = parse_file(args.input_path)
    
    # Calculate bounds if not provided via command line
    if args.bounds is None:
        if alive_cells:
            xs = [coord[0] for coord in alive_cells]
            ys = [coord[1] for coord in alive_cells]
            min_x, max_x = min(xs), max(xs)
            min_y, max_y = min(ys), max(ys)
            # Add padding of 10 cells on all sides
            padding = 10
            bounds = [min_x - padding, max_x + padding, min_y - padding, max_y + padding]
        else:
            # Default 50x50 grid if input is empty
            bounds = [0, 49, 0, 49]
    else:
        bounds = args.bounds
    
    # Set output path to repo root if not provided
    if args.output_path is None:
        output_path = os.path.join(os.path.dirname(__file__), '../..')
        output_path = os.path.abspath(output_path)
    else:
        output_path = args.output_path
    
    # Create Frames directory if it doesn't exist
    frames_dir = os.path.join(os.path.dirname(__file__), '../../Frames')
    frames_dir = os.path.abspath(frames_dir)
    os.makedirs(frames_dir, exist_ok=True)
    
    # Save initial configuration 5 times
    current_generation = alive_cells
    grid = list2array_bounds(current_generation, bounds)
    for i in range(5):
        save_frame(grid, i, multiplier=args.multiplier)
    
    # Run simulation and save frames
    frame_number = 5
    for step in range(args.timesteps):
        # Calculate next generation
        current_generation = simulation_step(current_generation)
        
        # Convert current generation to grid
        grid = list2array_bounds(current_generation, bounds)
        
        # Save frame
        save_frame(grid, frame_number, multiplier=args.multiplier)
        frame_number += 1
    
    # Create GIF from frames
    repo_root = os.path.join(os.path.dirname(__file__), '../..')
    repo_root = os.path.abspath(repo_root)
    
    try:
        frames = []
        total_frames = 5 + args.timesteps
        for i in range(total_frames):
            frame_path = os.path.join(frames_dir, f'frame_{i:04d}.png')
            if os.path.exists(frame_path):
                frames.append(Image.open(frame_path))
        
        if frames:
            gif_path = os.path.join(repo_root, 'game_of_life.gif')
            frames[0].save(gif_path, 
                           save_all=True, 
                           append_images=frames[1:], 
                           duration=100, 
                           loop=0)
            print(f"GIF saved to {gif_path}")
        else:
            print("No frames generated")
    finally:
        # Clean up Frames directory
        if os.path.exists(frames_dir):
            for file in os.listdir(frames_dir):
                file_path = os.path.join(frames_dir, file)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            print(f"Cleaned up {frames_dir}")


if __name__ == "__main__":
    main()