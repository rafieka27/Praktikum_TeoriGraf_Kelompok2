import matplotlib.pyplot as plt


def visualizeTour(board, closed):
    n = len(board)

    positions = {}

    for y in range(n):
        for x in range(n):
            positions[board[y][x]] = (x + 0.5, y + 0.5)

    # Draw chessboard grid
    fig, ax = plt.subplots(figsize=(8, 8))

    for i in range(n + 1):
        ax.plot([0, n], [i, i], color="gray", linewidth=1)
        ax.plot([i, i], [0, n], color="gray", linewidth=1)

    # Draw knight's path
    for step in range(n * n - 1):
        x1, y1 = positions[step]
        x2, y2 = positions[step + 1]

        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.2},
        )

    # Close the tour
    if closed:
        x1, y1 = positions[n * n - 1]
        x2, y2 = positions[0]

        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops={"arrowstyle": "->", "color": "red", "lw": 1.5},
        )

    # Mark starting position
    x, y = positions[0]
    ax.scatter(x, y, color="red", s=40, zorder=5)

    ax.set_xlim(0, n)
    ax.set_ylim(n, 0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("Closed Knight's Tour" if closed else "Open Knight's Tour")

    plt.show()


def countOptions(board, x, y, dir):
    count = 0
    n = len(board)

    for i in range(8):
        nx = x + dir[i][0]
        ny = y + dir[i][1]

        if 0 <= nx < n and 0 <= ny < n and board[ny][nx] == -1:
            count += 1

    return count


def getSortedMoves(board, x, y, dir):
    moveList = []
    n = len(board)

    for i in range(8):
        nx = x + dir[i][0]
        ny = y + dir[i][1]

        if 0 <= nx < n and 0 <= ny < n and board[ny][nx] == -1:
            options = countOptions(board, nx, ny, dir)
            moveList.append([options, i])

    moveList.sort()

    return moveList


def knightTourUtil(x, y, step, n, board, dir, startX, startY, closed):
    if step == n * n:
        if not closed:
            return True

        for i in range(8):
            nx = x + dir[i][0]
            ny = y + dir[i][1]

            if nx == startX and ny == startY:
                return True

        return False

    moves = getSortedMoves(board, x, y, dir)

    for move in moves:
        dirIdx = move[1]
        nx = x + dir[dirIdx][0]
        ny = y + dir[dirIdx][1]

        board[ny][nx] = step

        if knightTourUtil(nx, ny, step + 1, n, board, dir, startX, startY, closed):
            return True

        # Backtrack
        board[ny][nx] = -1

    return False


def knightTour(square, startX, startY, closed):
    dir = [[2, 1], [1, 2], [-1, 2], [-2, 1], [-2, -1], [-1, -2], [1, -2], [2, -1]]

    board = [[-1] * square for _ in range(square)]

    board[startY][startX] = 0

    if knightTourUtil(startX, startY, 1, square, board, dir, startX, startY, closed):
        return board

    return []


# rebase
# def knightTour(square, startX, startY, closed):
#     dir = [[2, 1], [1, 2], [-1, 2], [-2, 1], [-2, -1], [-1, -2], [1, -2], [2, -1]]

#     board = [[-1] * square for _ in range(square)]

#     if not closed:
#         board[startY][startX] = 0
#         if knightTourUtil(startX, startY, 1, square, board, dir, startX, startY, False):
#             return board
#         return []

#     # closed: solve from (0, 0), then renumber
#     board[0][0] = 0
#     if not knightTourUtil(0, 0, 1, square, board, dir, 0, 0, True):
#         return []

#     shift = board[startY][startX]
#     return [[(v - shift) % (square * square) for v in row] for row in board]


if __name__ == "__main__":
    square = 8
    print("=== KNIGHT'S TOUR ===")
    print("Enter the index of starting location (0-based indexing)")
    startX = int(input("index of x: "))
    startY = int(input("index of x: "))

    print("1. Open Knight's Tour")
    print("2. Closed Knight's Tour")

    choice = input("Choose mode (1/2): ")

    closed = choice == "2"

    result = knightTour(square, startX, startY, closed)

    if result:
        visualizeTour(result, closed)
    else:
        print("No knight's tour found.")
