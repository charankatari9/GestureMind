
import heapq

# Goal state
GOAL = (0, 1, 2,
        3, 4, 5,
        6, 7, 8)


# Calculate Manhattan distance
def heuristic(board):

    distance = 0

    for position, tile in enumerate(board):

        if tile == 8:
            continue

        current_row, current_col = divmod(position, 3)

        goal_row, goal_col = divmod(tile, 3)

        distance += abs(current_row - goal_row)
        distance += abs(current_col - goal_col)

    return distance


# Generate possible next states
def get_neighbors(board):

    neighbors = []

    empty = board.index(8)

    row, col = divmod(empty, 3)

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in directions:

        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_position = new_row * 3 + new_col

            new_board = list(board)

            new_board[empty], new_board[new_position] = (
                new_board[new_position],
                new_board[empty]
            )

            neighbors.append(tuple(new_board))

    return neighbors


# A* algorithm
def solve_puzzle(start):

    start = tuple(start)

    if start == GOAL:
        return []

    open_list = []

    heapq.heappush(
        open_list,
        (heuristic(start), 0, start)
    )

    parent = {start: None}

    cost = {start: 0}

    while open_list:

        f, g, current = heapq.heappop(open_list)

        if current == GOAL:

            path = []

            while current != start:

                path.append(current)

                current = parent[current]

            path.reverse()

            return path

        if g != cost[current]:
            continue

        for neighbor in get_neighbors(current):

            new_cost = g + 1

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost

                parent[neighbor] = current

                f = new_cost + heuristic(neighbor)

                heapq.heappush(
                    open_list,
                    (f, new_cost, neighbor)
                )

    return None


# Test the solver
if __name__ == "__main__":

    board = [
        1, 0, 2,
        3, 4, 5,
        6, 7, 8
    ]

    solution = solve_puzzle(board)

    print("Solution:", solution)

    if solution:
        print("Number of moves:", len(solution))
