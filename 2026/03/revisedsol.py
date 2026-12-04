import sys

file = sys.argv[1]

pts = []

with open(file) as f:
   pts = [(x, y) for y, line in enumerate(f.readlines()) for x, letter in enumerate(line.strip()) if letter == "#"] 

d = sum(
    1
    for a in pts
    for b in pts
    if a[1] == b[1] and
    a[0] > b[0] and
    (a[0], a[1] + abs(a[0] - b[0])) in pts and
    (b[0], b[1] + abs(a[0] - b[0])) in pts
)

#def not the right answer but gave up
e = sum(
    1
    for x1, y1 in pts
    for x2, y2 in pts
    if x2 > x1 and y2 <= y1 and
    (x1 - abs(y1 - y2), y1 + x1 + x2) in pts and
    (x2 - abs(y1 - y2), y2 + x1 + x2) in pts
    )

print(d)
print(e)
