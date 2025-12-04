"""
Rubik's Cube representation and basic operations.
"""

class RubiksCube:
    """
    Represents a 3x3x3 Rubik's Cube.
    Face notation: U (Up), D (Down), F (Front), B (Back), R (Right), L (Left)
    """
    
    def __init__(self, state=None):
        """
        Initialize a solved cube or from a given state.
        state: 54-character string representing the cube state (6 faces * 9 stickers each)
        Colors: W=White, Y=Yellow, R=Red, O=Orange, G=Green, B=Blue
        """
        if state is None:
            # Solved state: U=W, D=Y, F=R, B=O, R=G, L=B
            self.state = ['W']*9 + ['R']*9 + ['G']*9 + ['O']*9 + ['B']*9 + ['Y']*9
        else:
            self.state = list(state) if isinstance(state, str) else state.copy()
    
    def get_face(self, face):
        """Get the 9 stickers of a face."""
        face_map = {'U': 0, 'F': 9, 'R': 18, 'B': 27, 'L': 36, 'D': 45}
        start = face_map[face]
        return self.state[start:start+9]
    
    def set_face(self, face, values):
        """Set the 9 stickers of a face."""
        face_map = {'U': 0, 'F': 9, 'R': 18, 'B': 27, 'L': 36, 'D': 45}
        start = face_map[face]
        self.state[start:start+9] = values
    
    def rotate_face_clockwise(self, face):
        """Rotate a face 90 degrees clockwise."""
        face_map = {'U': 0, 'F': 9, 'R': 18, 'B': 27, 'L': 36, 'D': 45}
        start = face_map[face]
        
        # Rotate the face itself
        face_stickers = self.state[start:start+9]
        rotated = [
            face_stickers[6], face_stickers[3], face_stickers[0],
            face_stickers[7], face_stickers[4], face_stickers[1],
            face_stickers[8], face_stickers[5], face_stickers[2]
        ]
        self.state[start:start+9] = rotated
        
        # Rotate adjacent edges
        if face == 'U':
            # Rotate top layer of F, R, B, L
            temp = self.state[9:12]  # F top row
            self.state[9:12] = self.state[36:39]  # L top row -> F top row
            self.state[36:39] = self.state[27:30]  # B top row -> L top row
            self.state[27:30] = self.state[18:21]  # R top row -> B top row
            self.state[18:21] = temp  # F top row -> R top row
        elif face == 'D':
            # Rotate bottom layer of F, L, B, R
            temp = self.state[15:18]  # F bottom row
            self.state[15:18] = self.state[18:21]  # R bottom row -> F bottom row
            self.state[18:21] = self.state[27:30]  # B bottom row -> R bottom row
            self.state[27:30] = self.state[36:39]  # L bottom row -> B bottom row
            self.state[36:39] = temp  # F bottom row -> L bottom row
        elif face == 'F':
            # Rotate front face edges (F clockwise from front)
            # U bottom row -> R left column -> D top row -> L right column -> U bottom row
            temp = [self.state[6], self.state[7], self.state[8]]  # U bottom row (6,7,8)
            # L right column (38,41,44) -> U bottom row (reversed)
            self.state[6] = self.state[44]  # L right column bottom -> U bottom left
            self.state[7] = self.state[41]  # L right column middle -> U bottom middle
            self.state[8] = self.state[38]  # L right column top -> U bottom right
            # D top row (45,46,47) -> L right column
            self.state[38] = self.state[45]  # D top row left -> L right column top
            self.state[41] = self.state[46]  # D top row middle -> L right column middle
            self.state[44] = self.state[47]  # D top row right -> L right column bottom
            # R left column (20,23,26) -> D top row (reversed)
            self.state[45] = self.state[26]  # R left column top -> D top row left
            self.state[46] = self.state[23]  # R left column middle -> D top row middle
            self.state[47] = self.state[20]  # R left column bottom -> D top row right
            # U bottom row -> R left column
            self.state[20] = temp[0]  # U bottom left -> R left column bottom
            self.state[23] = temp[1]  # U bottom middle -> R left column middle
            self.state[26] = temp[2]  # U bottom right -> R left column top
        elif face == 'B':
            # Rotate back face edges
            temp = [self.state[0], self.state[1], self.state[2]]  # U top row
            self.state[0] = self.state[18]  # R right column top -> U top left
            self.state[1] = self.state[21]  # R right column middle -> U top middle
            self.state[2] = self.state[24]  # R right column bottom -> U top right
            self.state[18] = self.state[53]  # D bottom row right -> R right column top
            self.state[21] = self.state[52]  # D bottom row middle -> R right column middle
            self.state[24] = self.state[51]  # D bottom row left -> R right column bottom
            self.state[51] = self.state[42]  # L left column bottom -> D bottom row left
            self.state[52] = self.state[39]  # L left column middle -> D bottom row middle
            self.state[53] = self.state[36]  # L left column top -> D bottom row right
            self.state[36] = temp[2]  # U top right -> L left column top
            self.state[39] = temp[1]  # U top middle -> L left column middle
            self.state[42] = temp[0]  # U top left -> L left column bottom
        elif face == 'R':
            # Rotate right face edges (R clockwise from right side)
            # U right column -> F right column -> D right column -> B left column -> U right column
            temp = [self.state[2], self.state[5], self.state[8]]  # U right column (2,5,8)
            self.state[2] = self.state[11]  # F right column (11,14,17) top -> U right column top
            self.state[5] = self.state[14]  # F right column middle -> U right column middle
            self.state[8] = self.state[17]  # F right column bottom -> U right column bottom
            self.state[11] = self.state[47]  # D right column (47,50,53) top -> F right column top
            self.state[14] = self.state[50]  # D right column middle -> F right column middle
            self.state[17] = self.state[53]  # D right column bottom -> F right column bottom
            # B left column (29,32,35) -> D right column (reversed)
            self.state[47] = self.state[35]  # B left column bottom -> D right column top
            self.state[50] = self.state[32]  # B left column middle -> D right column middle
            self.state[53] = self.state[29]  # B left column top -> D right column bottom
            # U right column -> B left column (reversed)
            self.state[29] = temp[2]  # U right column bottom -> B left column top
            self.state[32] = temp[1]  # U right column middle -> B left column middle
            self.state[35] = temp[0]  # U right column top -> B left column bottom
        elif face == 'L':
            # Rotate left face edges
            temp = [self.state[0], self.state[3], self.state[6]]  # U left column
            self.state[0] = self.state[29]  # B right column top -> U left column top
            self.state[3] = self.state[32]  # B right column middle -> U left column middle
            self.state[6] = self.state[35]  # B right column bottom -> U left column bottom
            self.state[29] = self.state[53]  # D left column top -> B right column top
            self.state[32] = self.state[50]  # D left column middle -> B right column middle
            self.state[35] = self.state[47]  # D left column bottom -> B right column bottom
            self.state[47] = self.state[15]  # F left column bottom -> D left column bottom
            self.state[50] = self.state[12]  # F left column middle -> D left column middle
            self.state[53] = self.state[9]  # F left column top -> D left column top
            self.state[9] = temp[2]  # U left column bottom -> F left column top
            self.state[12] = temp[1]  # U left column middle -> F left column middle
            self.state[15] = temp[0]  # U left column top -> F left column bottom
    
    def rotate_face_counterclockwise(self, face):
        """Rotate a face 90 degrees counterclockwise (3 clockwise rotations)."""
        for _ in range(3):
            self.rotate_face_clockwise(face)
    
    def rotate_face_180(self, face):
        """Rotate a face 180 degrees."""
        for _ in range(2):
            self.rotate_face_clockwise(face)
    
    def apply_move(self, move):
        """
        Apply a move notation.
        Format: face (U, D, F, B, R, L) + optional modifier (' = 180°, '2 = 180°, ' = counterclockwise)
        """
        if len(move) == 0:
            return
        
        face = move[0]
        modifier = move[1:] if len(move) > 1 else ''
        
        if modifier == "'" or modifier == '3':
            self.rotate_face_counterclockwise(face)
        elif modifier == '2' or modifier == '²':
            self.rotate_face_180(face)
        else:
            self.rotate_face_clockwise(face)
    
    def apply_moves(self, moves):
        """Apply a sequence of moves (space-separated string or list)."""
        if isinstance(moves, str):
            moves = moves.split()
        for move in moves:
            self.apply_move(move)
    
    def copy(self):
        """Create a copy of the cube."""
        return RubiksCube(self.state.copy())
    
    def __str__(self):
        """String representation of the cube state."""
        return ''.join(self.state)
    
    def is_solved(self):
        """Check if the cube is in solved state."""
        solved = RubiksCube()
        return self.state == solved.state
    
    def get_state_string(self):
        """Get the cube state as a string."""
        return ''.join(self.state)

