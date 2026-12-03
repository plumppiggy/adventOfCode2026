with open("input.txt", "r") as file:
  input = [[col for col in row.strip()] for row in file.readlines()]

def check_square(p1, p2, grid):
  x1, y1 = p1
  x2, y2 = p2
  dist = x2 - x1

  if y1 + dist >= len(grid):
    return 0

  if grid[y1 + dist][x1] == "#" and grid[y2 + dist][x2] == "#":
    return 1
  else:
    return 0


ans = 0
for y in range(len(input)):
  for x1 in range(len(input[0]) - 1):
    if input[y][x1] == "#":
      for x2 in range(x1 + 1, len(input[0])):
        if input[y][x2] == "#":
          ans += check_square((x1, y), (x2, y), input)

print("Part 1: ", ans)
  