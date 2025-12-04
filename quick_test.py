"""Quick test to verify cube operations."""
from rubiks_cube import RubiksCube

# Test: Apply moves and verify they work
cube = RubiksCube()
print("Testing basic operations...")

# Test 1: Single move and inverse
cube.apply_move("R")
cube.apply_move("R'")
assert cube.is_solved(), "R R' should return to solved"
print("✓ R R' works")

# Test 2: 4-move algorithm
cube.apply_moves("R U R' U'")
cube.apply_moves("U R U' R'")
assert cube.is_solved(), "4-move algorithm should work"
print("✓ 4-move algorithm works")

# Test 3: Scramble and solve manually
cube.apply_moves("R U R' U'")
solution = "U R U' R'"
cube.apply_moves(solution)
assert cube.is_solved(), "Manual solve should work"
print("✓ Manual solve works")

print("\nAll basic tests passed! The cube representation is working correctly.")

