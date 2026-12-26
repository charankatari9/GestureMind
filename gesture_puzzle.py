
import cv2
import mediapipe as mp
import numpy as np
import random
import math
import time

from solver import solve_puzzle


# -------------------------
# GAME SETTINGS
# -------------------------

SIZE = 600
GRID = 3
TILE = SIZE // GRID

GOAL_BOARD = list(range(9))


# -------------------------
# WEBCAM INITIALIZATION
# -------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Webcam not detected!")
    exit()

print("GestureMind Started!")
print("Press C to capture your photo")
print("Press Q to quit")


# -------------------------
# CAPTURE USER PHOTO
# -------------------------

captured_image = None

while True:

    success, frame = camera.read()

    if not success:
        print("Camera error!")
        break

    frame = cv2.flip(frame, 1)
    display_frame = frame.copy()

    cv2.putText(
        display_frame,
        "Press C to Capture Photo | Q to Quit",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.imshow("GestureMind Camera", display_frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c') or key == ord('C'):
        captured_image = frame.copy()
        print("Photo captured!")
        break

    if key == ord('q') or key == ord('Q'):
        camera.release()
        cv2.destroyAllWindows()
        exit()


if captured_image is None:
    camera.release()
    cv2.destroyAllWindows()
    exit()

cv2.destroyAllWindows()


# -------------------------
# CREATE PUZZLE FROM PHOTO
# -------------------------

image = cv2.resize(captured_image, (SIZE, SIZE))

pieces = []

for row in range(GRID):
    for col in range(GRID):

        y = row * TILE
        x = col * TILE

        pieces.append(
            image[y:y + TILE, x:x + TILE].copy()
        )


# -------------------------
# SHUFFLE PUZZLE
# -------------------------

board = list(range(9))

# Shuffle using valid moves so the puzzle is solvable
for _ in range(100):

    empty = board.index(8)

    neighbors = []

    for i in range(9):

        row, col = divmod(i, GRID)
        erow, ecol = divmod(empty, GRID)

        if abs(row - erow) + abs(col - ecol) == 1:
            neighbors.append(i)

    choice = random.choice(neighbors)

    board[choice], board[empty] = (
        board[empty],
        board[choice]
    )


# Guarantee the starting board is not already solved
if board == GOAL_BOARD:
    board[7], board[8] = board[8], board[7]


print("Shuffled board:", board)


# -------------------------
# MEDIAPIPE HAND TRACKING
# -------------------------

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)


# -------------------------
# GAME VARIABLES
# -------------------------

pinching = False
previous_pinch = False

selected_tile = None
hint_tile = None

cursor_x = 0
cursor_y = 0

hand_detected = False

game_start = time.time()
solved_time = None
game_won = False


# -------------------------
# CONFETTI PARTICLES
# -------------------------

confetti_colors = [
    (0, 255, 255),
    (255, 0, 255),
    (0, 255, 0),
    (255, 255, 0),
    (0, 165, 255),
    (255, 255, 255)
]

confetti = []

for i in range(60):

    confetti.append([
        random.randint(0, SIZE - 1),
        random.randint(-SIZE, 0),
        random.choice(confetti_colors),
        random.randint(3, 6),
        random.randint(2, 6)
    ])


# -------------------------
# DRAW PUZZLE
# -------------------------

def draw_puzzle():

    screen = np.zeros(
        (SIZE, SIZE, 3),
        dtype=np.uint8
    )

    for position in range(9):

        tile_number = board[position]

        if tile_number == 8:
            continue

        row, col = divmod(position, GRID)

        y = row * TILE
        x = col * TILE

        screen[y:y + TILE, x:x + TILE] = pieces[tile_number]

        color = (255, 255, 255)

        if position == selected_tile:
            color = (0, 255, 0)

        if position == hint_tile:
            color = (0, 0, 255)

        cv2.rectangle(
            screen,
            (x, y),
            (x + TILE, y + TILE),
            color,
            3
        )

    return screen


# -------------------------
# MAIN GAME LOOP
# -------------------------

while True:

    success, frame = camera.read()

    if not success:
        print("Camera error!")
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    results = hands.process(rgb)

    pinching = False
    hand_detected = False

    # -------------------------
    # HAND DETECTION
    # -------------------------

    if results.multi_hand_landmarks:

        hand_detected = True

        hand = results.multi_hand_landmarks[0]

        mp_draw.draw_landmarks(
            frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )

        index = hand.landmark[8]
        thumb = hand.landmark[4]

        cursor_x = int(index.x * SIZE)
        cursor_y = int(index.y * SIZE)

        cursor_x = max(0, min(cursor_x, SIZE - 1))
        cursor_y = max(0, min(cursor_y, SIZE - 1))

        distance = math.sqrt(
            (thumb.x - index.x) ** 2 +
            (thumb.y - index.y) ** 2
        )

        if distance < 0.07:
            pinching = True


    # -------------------------
    # GESTURE CONTROLS
    # -------------------------

    if not game_won:

        # Pinch started
        if pinching and not previous_pinch:

            row = cursor_y // TILE
            col = cursor_x // TILE

            position = row * GRID + col

            if 0 <= position < 9 and board[position] != 8:

                selected_tile = position


        # Pinch released
        if previous_pinch and not pinching:

            if selected_tile is not None:

                row = cursor_y // TILE
                col = cursor_x // TILE

                target = row * GRID + col

                if 0 <= target < 9:

                    empty = board.index(8)

                    if target == empty:

                        sr, sc = divmod(selected_tile, GRID)
                        er, ec = divmod(empty, GRID)

                        # Only adjacent tiles can move
                        if abs(sr - er) + abs(sc - ec) == 1:

                            board[selected_tile], board[empty] = (
                                board[empty],
                                board[selected_tile]
                            )

                            hint_tile = None

            selected_tile = None

    previous_pinch = pinching


    # -------------------------
    # CHECK WIN CONDITION
    # -------------------------

    if not game_won and board == GOAL_BOARD:

        game_won = True
        solved_time = time.time()

        selected_tile = None

        print("PUZZLE SOLVED!")


    # -------------------------
    # DRAW PUZZLE WINDOW
    # -------------------------

    puzzle = draw_puzzle()

    if hand_detected and not game_won:

        cv2.circle(
            puzzle,
            (cursor_x, cursor_y),
            10,
            (0, 255, 0),
            -1
        )

    cv2.putText(
        puzzle,
        "Pinch and move tile to empty box",
        (10, 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 255, 255),
        1
    )

    cv2.putText(
        puzzle,
        "H: Hint | Q: Quit",
        (10, 580),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )


    # -------------------------
    # VICTORY CELEBRATION
    # -------------------------

    if game_won:

        # Calculate actual solving time
        elapsed = solved_time - game_start

        # Celebration background
        overlay = puzzle.copy()

        cv2.rectangle(
            overlay,
            (40, 150),
            (560, 450),
            (40, 20, 80),
            -1
        )

        puzzle = cv2.addWeighted(
            overlay,
            0.85,
            puzzle,
            0.15,
            0
        )

        # Animate falling confetti
        for particle in confetti:

            particle[1] += particle[4]

            if particle[1] > SIZE:
                particle[0] = random.randint(0, SIZE - 1)
                particle[1] = random.randint(-50, -10)

            cv2.circle(
                puzzle,
                (particle[0], particle[1]),
                particle[3],
                particle[2],
                -1
            )

        # Victory message
        cv2.putText(
            puzzle,
            "PUZZLE SOLVED!",
            (85, 235),
            cv2.FONT_HERSHEY_DUPLEX,
            1.3,
            (0, 215, 255),
            3
        )

        cv2.putText(
            puzzle,
            "AMAZING! YOU DID IT!",
            (105, 295),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.85,
            (255, 255, 255),
            2
        )

        cv2.putText(
            puzzle,
            f"Time: {elapsed:.1f} seconds",
            (155, 350),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 150),
            2
        )

        cv2.putText(
            puzzle,
            "Press Q to Exit",
            (185, 405),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )


    # -------------------------
    # KEYBOARD CONTROLS
    # -------------------------

    cv2.imshow("GestureMind Puzzle", puzzle)
    cv2.imshow("Hand Tracking", frame)

    key = cv2.waitKey(10) & 0xFF

    if key == ord('h') or key == ord('H'):

        if not game_won:

            solution = solve_puzzle(board)

            if solution:
                next_board = solution[0]
                hint_tile = next_board.index(8)
            else:
                hint_tile = None

    if key == ord('q') or key == ord('Q') or key == 27:
        break


# -------------------------
# CLOSE PROGRAM
# -------------------------

camera.release()
hands.close()
cv2.destroyAllWindows()

print("GestureMind Closed!")
