import sys

name = sys.argv[1]

cools=[]

with open(name) as input:
    cools = [int(hi.strip()) for hi in input.readlines()]


d = {}

for num in cools:
    d.setdefault(num, 0)
    d[num] += 1


a = sorted(d.items(), key=lambda x: x[1])

print(a[-1][0] * a[-2][0] * a[-3][0])

print(a[0][0] * a[1][0] * a[2][0])

print(a[:4])
