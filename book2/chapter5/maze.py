# S = start, F = finish, O = oil slick, # = wall
MAZE = ["S..#....",
        ".#.#.##.",
        ".#...#..",
        ".###O#.#",
        ".....#.F",
        ".##....."]
MOVES = {"up": (-1, 0), "down": (1, 0),
         "left": (0, -1), "right": (0, 1)}
POINTS = {"F": 50, "O": -50}   # any other step costs 1

def find(maze, letter):
    for r, row in enumerate(maze):
        if letter in row:
            return r, row.index(letter)

def step(maze, place, move, points=POINTS):
    """Return the new place, the points, and if it's over."""
    r = place[0] + MOVES[move][0]
    c = place[1] + MOVES[move][1]
    if not (0 <= r < len(maze) and 0 <= c < len(maze[0])):
        r, c = place              # bumped the edge
    elif maze[r][c] == "#":
        r, c = place              # bumped a wall
    tile = maze[r][c]
    return (r, c), points.get(tile, -1), tile in "FO$"
