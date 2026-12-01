
from collections import Counter

with open("input.txt", "r") as file:
  numbers = [int(line.strip()) for line in file]

counts = Counter(numbers)
top_three = [number for number, count in counts.most_common(3)]
bottom_three = [number for number, count in counts.most_common()[:-4:-1]]

ans = 1
ans_two = 1

for num in top_three:
  ans *= num

for num in bottom_three:
  ans_two *= num


print(ans)
print(ans_two)
