import sys

file = sys.argv[1]
d = "roygbv" 
curr = 0
tot = 0
with open(file) as input:
    instructions = [d.find(i) for i in input.readline().strip()]

for i in instructions:
    tot += (i - curr + 6) % 6 or 6
    curr = i

print(tot)
print(len(instructions)*6 - 5)

