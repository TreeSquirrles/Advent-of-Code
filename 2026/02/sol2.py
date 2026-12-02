import sys

file = sys.argv[1]


d = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open(file) as input:
    instructions = [d[i] for i in input.readline().strip()]

counts = [instructions.count(i) for i in range(6)]

print(sum(counts)*6 - 5)

