"""
Main solver interface for Rubik's Cube using God's Algorithm.
"""

from rubiks_cube import RubiksCube
from gods_algorithm_solver import GodsAlgorithmSolver
import random

def scramble_cube(cube, num_moves=25):
    """
    Scramble a cube with random moves.
    """
    moves = ['U', "U'", 'U2', 'D', "D'", 'D2', 
             'F', "F'", 'F2', 'B', "B'", 'B2',
             'R', "R'", 'R2', 'L', "L'", 'L2']
    
    scramble_sequence = []
    last_face = None
    
    for _ in range(num_moves):
        # Avoid repeating the same face
        available_moves = [m for m in moves if m[0] != last_face]
        move = random.choice(available_moves)
        scramble_sequence.append(move)
        cube.apply_move(move)
        last_face = move[0]
    
    return scramble_sequence

def print_cube_state(cube):
    """
    Print a visual representation of the cube.
    """
    state = cube.state
    
    # Print top face (U)
    print("      ", state[0], state[1], state[2])
    print("      ", state[3], state[4], state[5])
    print("      ", state[6], state[7], state[8])
    print()
    
    # Print middle layer (L, F, R, B)
    print(state[36], state[37], state[38], " ", 
          state[9], state[10], state[11], " ",
          state[18], state[19], state[20], " ",
          state[27], state[28], state[29])
    print(state[39], state[40], state[41], " ",
          state[12], state[13], state[14], " ",
          state[21], state[22], state[23], " ",
          state[30], state[31], state[32])
    print(state[42], state[43], state[44], " ",
          state[15], state[16], state[17], " ",
          state[24], state[25], state[26], " ",
          state[33], state[34], state[35])
    print()
    
    # Print bottom face (D)
    print("      ", state[45], state[46], state[47])
    print("      ", state[48], state[49], state[50])
    print("      ", state[51], state[52], state[53])
    print()

def main():
    """
    Main function to demonstrate the solver.
    """
    print("=" * 60)
    print("Rubik's Cube Solver - God's Algorithm")
    print("=" * 60)
    print()
    
    # Create a solved cube
    cube = RubiksCube()
    print("Initial solved cube:")
    print_cube_state(cube)
    
    # Scramble the cube
    print("Scrambling cube...")
    scramble = scramble_cube(cube, num_moves=20)
    print(f"Scramble sequence ({len(scramble)} moves):")
    print(" ".join(scramble))
    print()
    print("Scrambled cube:")
    print_cube_state(cube)
    print()
    
    # Solve the cube using God's algorithm
    print("=" * 60)
    print("Solving cube...")
    print("=" * 60)
    
    # Use God's algorithm for optimal solutions
    solver = GodsAlgorithmSolver(max_depth=25, timeout=600)  # 10 minute timeout, max depth 25
    solution = solver.solve(cube)
    
    if solution:
        print("\n" + "=" * 60)
        print("SOLUTION FOUND!")
        print("=" * 60)
        print(f"Solution ({len(solution)} moves):")
        print(" ".join(solution))
        print()
        
        # Verify solution
        test_cube = RubiksCube()
        test_cube.apply_moves(scramble)
        test_cube.apply_moves(solution)
        
        if test_cube.is_solved():
            print("✓ Solution verified: Cube is solved!")
        else:
            print("✗ Warning: Solution verification failed")
    else:
        print("\n✗ Could not find a solution")
        print("This might be due to:")
        print("  - Cube state is invalid")
        print("  - Search depth limits too low")
        print("  - Implementation needs refinement")

if __name__ == "__main__":
    main()

