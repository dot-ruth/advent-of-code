def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    count = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == '#':

                for side in range(1, min(rows-r, cols-c)):

                    if (grid[r][c+side] == '#' and
                        grid[r+side][c] == '#' and
                        grid[r+side][c+side] == '#'):

                        count += 1

    return count


def count_rotated_squares(grid):
    trees = set()

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == '#':
                trees.add((x, y))

    points = list(trees)
    count = 0

    # Try every pair of trees
    for i in range(len(points)):
        for j in range(i + 1, len(points)):

            x1, y1 = points[i]
            x2, y2 = points[j]

            dx = x2 - x1
            dy = y2 - y1

            # Try both possible 90-degree rotations
            for sign in [1, -1]:

                # Calculate the other two corners
                x3 = x2 - sign * dy
                y3 = y2 + sign * dx

                x4 = x1 - sign * dy
                y4 = y1 + sign * dx

                # Check whether both corners contain trees
                if (x3, y3) in trees and (x4, y4) in trees:
                    count += 1

    # Each square is counted once for each of its four sides
    return count // 4


grid = []

while True:
    try:
        line = input().strip()

        if not line:
            break

        grid.append(line)

    except EOFError:
        break

print(count_squares(grid))
print(count_rotated_squares(grid))