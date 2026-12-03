import sys

file = sys.argv[1]

cools = []
with open(file) as input:
   cools = [[l for l in i.strip()] for i in input.readlines()] 


mh = len(cools)
mw = len(cools[0])

#find the corners and shit

def lazers(x, y):
    i, j = (1, 0)
    ret = 0
    while (x+i < mw):
        if cools[y][x + i] == "#":
            if y+i < mh and cools[y+i][x] == "#" and cools[y+i][x+i] == "#":
                ret += 1
                print("x: ", x, "i: ", i, "y: ", y)
        i += 1
    return ret

tot = 0
for i in range(mh):
    for j in range(mw):
        if cools[i][j] == "#":
            tot += lazers(j, i)


print(tot)


