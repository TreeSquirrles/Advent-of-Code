import sys

file = sys.argv[1]

d = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

curr = 0
tot = 0
with open(file) as input:
    instructions = [d[i] for i in input.readline().strip()]

for i in instructions:
    tot += (i - curr + 6) % 6 or 6
    curr = i

print(tot)

counts = [instructions.count(i) for i in range(6)]

print(sum(counts)*6 - 5)

