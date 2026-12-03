import sys

file = sys.argv[1]

cools = []
with open(file) as input:
   cools = [[l for l in i.strip()] for i in input.readlines()] 


mh = len(cools)
mw = len(cools[0])

class Point:
    def __init__(self, p1, p2):
        self.x = p1
        self.y = p2
    def __repr__(self):
        return f"X: {self.x}, Y: {self.y}"

def betterLazers(p1:Point, p2:Point):
    offx = p2.x - p1.x
    offy = p2.y - p1.y
    ret = 0
    if p2.y + offx < mh and p2.x - offy < mw and cools[p2.y + offx][p2.x - offy] == "#":
        if p1.x - offy >= 0 and cools[p1.y + offx][p1.x - offy] == "#":
            ret += 1
    return ret

tot = 0
for i in range(mh):
    for j in range(mw):
        if cools[i][j] == "#":
            for k in range(i, mh):
                for l in range(j+1, mw):
                    if cools[k][l] == "#":
                        tot += betterLazers(Point(j, i), Point(l, k))


print(tot)

