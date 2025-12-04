# Rubik's Cube Solver - God's Algorithm

A Python implementation of God's algorithm for solving 3x3x3 Rubik's cubes optimally.

## Requirements

- **Python 3.7+** (Python 3.8 or higher recommended)
- No external dependencies required (uses only Python standard library)

**Note**: If Python is not installed, see [SETUP.md](SETUP.md) for installation instructions.

## Overview

This project implements a Rubik's cube solver using God's algorithm, which finds the optimal (shortest) solution for any cube state. The algorithm uses IDA* (Iterative Deepening A*) search with an admissible heuristic to guarantee finding the minimum number of moves required to solve the cube.

### Algorithm Description

God's algorithm uses IDA* search:
- **Iterative Deepening**: Searches with increasing depth limits until a solution is found
- **A* Search**: Uses a heuristic function to guide the search efficiently
- **Admissible Heuristic**: Never overestimates the distance to the goal, guaranteeing optimality
- **Optimal Solutions**: Always finds the shortest possible solution

## Files

- `rubiks_cube.py` - Core Rubik's cube representation and move operations
- `gods_algorithm_solver.py` - God's algorithm solver implementation
- `solver.py` - Main interface with scrambling and solving functionality

## Usage

### Basic Usage

Run the solver with a scrambled cube:

```bash
python solver.py
```

This will:
1. Create a solved cube
2. Scramble it with random moves
3. Solve it using God's algorithm (finding optimal solution)
4. Display the solution and verify it

### Programmatic Usage

```python
from rubiks_cube import RubiksCube
from gods_algorithm_solver import GodsAlgorithmSolver

# Create a cube
cube = RubiksCube()

# Scramble it (or apply your own moves)
cube.apply_moves("R U R' U' R' F R F'")

# Solve it with God's algorithm (finds optimal solution)
solver = GodsAlgorithmSolver(max_depth=25, timeout=600)
solution = solver.solve(cube)

if solution:
    print(f"Optimal solution ({len(solution)} moves): {' '.join(solution)}")
    # Apply solution to verify
    cube.apply_moves(solution)
    print(f"Solved: {cube.is_solved()}")
```

### Custom Scrambles

You can apply your own scramble sequence:

```python
from rubiks_cube import RubiksCube
from gods_algorithm_solver import GodsAlgorithmSolver

cube = RubiksCube()
cube.apply_moves("F R' U' D2 B L F2 R U2 D' F' B2 U D")

solver = GodsAlgorithmSolver(max_depth=25, timeout=600)
solution = solver.solve(cube)
```

## Move Notation

The solver uses standard Rubik's cube notation:

- **F, B, R, L, U, D**: Clockwise 90° rotation of Front, Back, Right, Left, Up, Down faces
- **F', B', R', L', U', D'**: Counterclockwise 90° rotation (prime moves)
- **F2, B2, R2, L2, U2, D2**: 180° rotation

## Cube State Representation

The cube is represented as a 54-character string (6 faces × 9 stickers each):
- **U** (Up): White (W)
- **D** (Down): Yellow (Y)
- **F** (Front): Red (R)
- **B** (Back): Orange (O)
- **R** (Right): Green (G)
- **L** (Left): Blue (B)

## Algorithm Details

### God's Algorithm
- Uses IDA* (Iterative Deepening A*) search
- Finds **optimal** (shortest) solutions
- Uses admissible heuristic (never overestimates)
- Guarantees minimum move count
- Best for: Finding the shortest possible solution

## Performance

- **Solution length**: Optimal (usually 15-20 moves for random scrambles)
- **Search depth**: Configurable (default: 25 moves, can be increased further)
- **Time complexity**: Exponential - can take seconds to minutes depending on scramble complexity
- **Best for**: Finding shortest solutions when optimality is important

## Solver Configuration

You can customize the solver behavior:

```python
solver = GodsAlgorithmSolver(
    max_depth=25,    # Maximum search depth (default: 25)
    timeout=600      # Timeout in seconds (default: 600 = 10 minutes)
)
```

## Limitations

This is a practical implementation of God's algorithm. For very complex scrambles:

1. The search space is exponential, so solving time can be long
2. Timeout may be reached for extremely difficult positions
3. For production use, you may want to:
   - Implement more sophisticated heuristics
   - Add pruning tables for faster search
   - Use pattern databases for better estimates
   - Add parallel search capabilities

## Future Improvements

- [ ] More sophisticated heuristic functions
- [ ] Pruning tables for faster search
- [ ] Pattern databases for better distance estimates
- [ ] Solution optimization (remove redundant moves)
- [ ] GUI visualization
- [ ] Progress indicators and statistics

## References

- [God's Algorithm](https://en.wikipedia.org/wiki/God%27s_algorithm)
- [IDA* Search Algorithm](https://en.wikipedia.org/wiki/Iterative_deepening_A*)
- [Optimal Rubik's Cube Solutions](https://en.wikipedia.org/wiki/Optimal_solutions_for_Rubik%27s_Cube)

## License

This project is provided as-is for educational purposes.

## Author

Implementation of God's algorithm for Rubik's cube solving.
