with open("input.txt", "r") as file:
  grid = [list(line.strip()) for line in file]

def check_square(top_left, top_right, grid):
  x1, y1 = top_left
  x2, y2 = top_right
  side_len = x2 - x1

  bottom_row = y1 + side_len
  if bottom_row >= len(grid):
    return 0

  if grid[bottom_row][x1] == "#" and grid[bottom_row][x2] == "#":
    return 1

  return 0


ans = 0

for y, row in enumerate(grid):
  for x1 in range(len(row) - 1):
    if row[x1] != "#":
      continue

    for x2 in range(x1 + 1, len(row)):
      if row[x2] != "#":
        continue

      ans += check_square((x1, y), (x2, y), grid)

print("Part 1: ", ans)
