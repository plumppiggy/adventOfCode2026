from collections import Counter

with open("input.txt", "r") as file:
  instructions = file.readline().strip()

pattern = "roygbv"

def walk(input):
  dist = 0
  for i in input:
    dist += 1
    while i != pattern[dist % len(pattern)]:
      dist += 1

  return dist

print("Part 1:", walk(instructions))

sort_input = "".join([i * instructions.count(i) for i in "rvbgyo"])
print("Part 2:", walk(sort_input))