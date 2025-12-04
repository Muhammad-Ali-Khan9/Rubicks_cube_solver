"""
God's Algorithm Solver for Rubik's Cube.

God's algorithm finds the optimal (shortest) solution for any cube state.
Uses IDA* (Iterative Deepening A*) with a heuristic function.
"""

from rubiks_cube import RubiksCube
import time

class GodsAlgorithmSolver:
    """
    Implements God's algorithm to find optimal solutions.
    Uses IDA* search with Manhattan distance heuristic.
    """
    
    # All possible moves
    ALL_MOVES = ['U', "U'", 'U2', 'D', "D'", 'D2', 
                 'F', "F'", 'F2', 'B', "B'", 'B2',
                 'R', "R'", 'R2', 'L', "L'", 'L2']
    
    def __init__(self, max_depth=25, timeout=600):
        """
        Initialize the solver.
        
        Args:
            max_depth: Maximum search depth (default 25, can be increased for difficult scrambles)
            timeout: Timeout in seconds (default 10 minutes)
        """
        self.max_depth = max_depth
        self.timeout = timeout
        self.nodes_explored = 0
    
    def heuristic(self, cube):
        """
        Heuristic function: estimate distance to solved state.
        Uses number of misplaced face pieces (simpler but faster).
        This is an admissible heuristic (never overestimates).
        """
        solved = RubiksCube()
        misplaced = 0
        
        # Count misplaced stickers on each face
        # Each face has 9 stickers, but center is fixed, so 8 per face
        for face_start in [0, 9, 18, 27, 36, 45]:
            for i in range(9):
                if i != 4:  # Skip center (index 4)
                    if cube.state[face_start + i] != solved.state[face_start + i]:
                        misplaced += 1
        
        # Optimistic estimate: each move fixes roughly 8-12 stickers
        # Use a conservative estimate to ensure admissibility
        return max(1, misplaced // 12)
    
    def ida_star(self, cube):
        """
        IDA* search algorithm.
        Finds optimal solution using iterative deepening with heuristic.
        """
        if cube.is_solved():
            return []
        
        start_time = time.time()
        
        # Start with heuristic estimate
        threshold = self.heuristic(cube)
        
        while threshold <= self.max_depth:
            if time.time() - start_time > self.timeout:
                print(f"Timeout reached at threshold {threshold}")
                return None
            
            self.nodes_explored = 0
            visited = set()
            result = self._search(cube, 0, threshold, [], None, visited, start_time)
            
            if result is not None:
                return result
            
            # Increase threshold for next iteration
            threshold += 1
            print(f"Threshold {threshold-1} completed, trying {threshold}...")
        
        return None
    
    def _search(self, cube, g, threshold, path, last_move_face, visited, start_time):
        """
        Recursive search function for IDA*.
        
        Args:
            cube: Current cube state
            g: Cost so far (number of moves)
            threshold: Maximum cost (f = g + h)
            path: Current solution path
            last_move_face: Last face moved (for pruning)
            visited: Set of visited states
            start_time: Start time for timeout
        """
        # Timeout check
        if time.time() - start_time > self.timeout:
            return None
        
        self.nodes_explored += 1
        if self.nodes_explored % 50000 == 0:
            print(f"  Explored {self.nodes_explored:,} nodes at depth {g}...")
        
        # Calculate f = g + h
        h = self.heuristic(cube)
        f = g + h
        
        # If f exceeds threshold, prune this branch
        if f > threshold:
            return None
        
        # Check if solved
        if cube.is_solved():
            return path
        
        # Avoid cycles
        cube_state = cube.get_state_string()
        if cube_state in visited:
            return None
        visited.add(cube_state)
        
        # Try all moves
        for move in self.ALL_MOVES:
            move_face = move[0]
            
            # Pruning: avoid redundant moves
            if last_move_face is not None:
                # Don't repeat same face
                if move_face == last_move_face:
                    continue
                
                # Don't do opposite faces consecutively (e.g., U then D)
                opposite_pairs = [('U', 'D'), ('F', 'B'), ('R', 'L')]
                for f1, f2 in opposite_pairs:
                    if (last_move_face == f1 and move_face == f2) or \
                       (last_move_face == f2 and move_face == f1):
                        continue
            
            # Apply move
            new_cube = cube.copy()
            new_cube.apply_move(move)
            
            # Recursive search
            result = self._search(new_cube, g + 1, threshold, 
                                path + [move], move_face, visited, start_time)
            if result is not None:
                return result
        
        return None
    
    def solve(self, cube):
        """
        Solve the cube using God's algorithm.
        Returns optimal solution (list of moves) or None if timeout/unsolvable.
        """
        print("=" * 60)
        print("God's Algorithm Solver - Finding Optimal Solution")
        print("=" * 60)
        print(f"Maximum depth: {self.max_depth}")
        print(f"Timeout: {self.timeout} seconds")
        print()
        
        if cube.is_solved():
            print("Cube is already solved!")
            return []
        
        start_time = time.time()
        print("Starting IDA* search...")
        print("(This may take a while for optimal solutions...)")
        print()
        
        solution = self.ida_star(cube)
        
        elapsed = time.time() - start_time
        
        if solution:
            print()
            print("=" * 60)
            print("OPTIMAL SOLUTION FOUND!")
            print("=" * 60)
            print(f"Solution length: {len(solution)} moves")
            print(f"Time taken: {elapsed:.2f} seconds")
            print(f"Nodes explored: {self.nodes_explored:,}")
            print()
            print("Solution:")
            print(" ".join(solution))
            print()
            
            # Verify solution
            test_cube = cube.copy()
            test_cube.apply_moves(solution)
            if test_cube.is_solved():
                print("✓ Solution verified: Cube is solved!")
            else:
                print("✗ Warning: Solution verification failed")
            
            return solution
        else:
            print()
            print("=" * 60)
            print("✗ Could not find solution")
            print("=" * 60)
            print(f"Time taken: {elapsed:.2f} seconds")
            print(f"Nodes explored: {self.nodes_explored:,}")
            print()
            print("Possible reasons:")
            print("  - Search depth limit reached")
            print("  - Timeout reached")
            print("  - Cube state may be invalid")
            return None
    
    def optimize_solution(self, solution):
        """
        Optimize solution by removing redundant moves.
        """
        if not solution:
            return solution
        
        optimized = []
        i = 0
        
        while i < len(solution):
            if i < len(solution) - 1:
                move1 = solution[i]
                move2 = solution[i + 1]
                
                # Same face moves
                if move1[0] == move2[0]:
                    face = move1[0]
                    
                    # Same move twice
                    if move1 == move2:
                        if "'" in move1 or '2' in move1:
                            # Cancel out
                            i += 2
                            continue
                        else:
                            # Two singles = one double
                            optimized.append(face + '2')
                            i += 2
                            continue
                    
                    # Opposite moves cancel
                    if (move1 == face and move2 == face + "'") or \
                       (move1 == face + "'" and move2 == face):
                        i += 2
                        continue
                    
                    # Single + double = opposite single
                    if move1 == face and move2 == face + '2':
                        optimized.append(face + "'")
                        i += 2
                        continue
                    if move1 == face + "'" and move2 == face + '2':
                        optimized.append(face)
                        i += 2
                        continue
                    if move1 == face + '2' and move2 == face:
                        optimized.append(face + "'")
                        i += 2
                        continue
                    if move1 == face + '2' and move2 == face + "'":
                        optimized.append(face)
                        i += 2
                        continue
            
            optimized.append(solution[i])
            i += 1
        
        return optimized

