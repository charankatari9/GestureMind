
import cv2
import numpy as np
import random

# Puzzle settings
SIZE = 600
GRID = 3
TILE = SIZE // GRID

# Load face image
image = cv2.imread("assets/face.jpg")

if image is None:
    print("Please add face.jpg inside the assets folder")
    exit()

# Resize image
image = cv2.resize(image, (SIZE, SIZE))

# Split image into 9 pieces
pieces = []

for row in range(GRID):
    for col in range(GRID):
        y1 = row * TILE
        y2 = y1 + TILE

        x1 = col * TILE
        x2 = x1 + TILE

        piece = image[y1:y2, x1:x2]
        pieces.append(piece)

# 8 tiles + 1 empty space
board = list(range(9))

# Check whether a tile can move
def move_tile(position):
    empty = board.index(8)

    row = position // GRID
    col = position % GRID

    empty_row = empty // GRID
    empty_col = empty % GRID

    # Only adjacent tiles can move
    if abs(row - empty_row) + abs(col - empty_col) == 1:
        board[position], board[empty] = (
            board[empty],
            board[position]
        )

# Shuffle using valid moves
for _ in range(100):
    empty = board.index(8)

    neighbors = []

    for i in range(9):
        row = i // GRID
        col = i % GRID

        empty_row = empty // GRID
        empty_col = empty % GRID

        if abs(row - empty_row) + abs(col - empty_col) == 1:
            neighbors.append(i)

    move_tile(random.choice(neighbors))

# Draw puzzle
def draw_puzzle():
    screen = np.zeros((SIZE, SIZE, 3), dtype=np.uint8)

    for position in range(9):
        tile_number = board[position]

        if tile_number == 8:
            continue

        row = position // GRID
        col = position % GRID

        y = row * TILE
        x = col * TILE

        screen[y:y+TILE, x:x+TILE] = pieces[tile_number]

        # Draw tile border
        cv2.rectangle(
            screen,
            (x, y),
            (x + TILE, y + TILE),
            (255, 255, 255),
            3
        )

    return screen

# Mouse control for testing
def mouse_click(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        row = y // TILE
        col = x // TILE

        position = row * GRID + col

        move_tile(position)

cv2.namedWindow("GestureMind Puzzle")
cv2.setMouseCallback("GestureMind Puzzle", mouse_click)

while True:
    screen = draw_puzzle()

    if board == list(range(9)):
        cv2.putText(
            screen,
            "PUZZLE SOLVED!",
            (120, 300),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0, 255, 0),
            3
        )

    cv2.imshow("GestureMind Puzzle", screen)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
