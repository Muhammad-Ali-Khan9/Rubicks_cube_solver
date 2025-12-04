"""
Simple test script to verify cube operations work correctly.
"""

from rubiks_cube import RubiksCube

def test_basic_operations():
    """Test basic cube operations."""
    print("Testing basic cube operations...")
    
    # Test 1: Create solved cube
    cube = RubiksCube()
    assert cube.is_solved(), "Cube should be solved initially"
    print("✓ Test 1 passed: Solved cube created correctly")
    
    # Test 2: Apply and undo a move
    cube.apply_move("R")
    assert not cube.is_solved(), "Cube should not be solved after R move"
    cube.apply_move("R'")
    assert cube.is_solved(), "Cube should be solved after R R'"
    print("✓ Test 2 passed: Move and inverse move work correctly")
    
    # Test 3: 180° rotation
    cube.apply_move("R2")
    assert not cube.is_solved(), "Cube should not be solved after R2"
    cube.apply_move("R2")
    assert cube.is_solved(), "Cube should be solved after R2 R2"
    print("✓ Test 3 passed: 180° rotations work correctly")
    
    # Test 4: Multiple moves
    cube.apply_moves("R U R' U'")
    # This is a common algorithm that should return to solved state
    cube.apply_moves("U R U' R'")
    assert cube.is_solved(), "Cube should be solved after R U R' U' U R U' R'"
    print("✓ Test 4 passed: Multiple moves work correctly")
    
    # Test 5: Copy functionality
    cube.apply_move("F")
    cube_copy = cube.copy()
    cube_copy.apply_move("F'")
    assert cube_copy.is_solved(), "Copy should work independently"
    print("✓ Test 5 passed: Cube copy works correctly")
    
    print("\nAll basic tests passed! ✓")

if __name__ == "__main__":
    test_basic_operations()

