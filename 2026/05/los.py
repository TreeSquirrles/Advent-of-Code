import sys

file = sys.argv[1]

def action(n: int, a: str):
    pn = n
    def should(u):
        return len(str(u)) > 4
    if len(a) == 1:
        n = int(str(n) + a)
        if should(n):
            n = pn
    if a[0] == "*":
        n =  n * int(a[1])
        if should(n):
            n = pn
    if a[0] == "/":
        n = int(n / float(a[1]))
        if should(n):
            n = pn
    if a == "oct":
        print(n)
        n = int(oct(n)[2:])
        if should(n):
            n = pn
    if a == "bksp":
        if len(str(n)) == 1:
            return -1
        n = int(str(n)[:-1])
    if len(a) == 4:
        n = int(str(n).replace(a[0], a[-1]))
    if a == "nothing":
        return n 
    return n 
    

with open(file) as f:
    actions = [i[1:-1] for i in f.readline().split()]
    actions.append("nothing")
searched = set()

queue = [0]

while len(queue) > 0:
    print(len(queue))
    p = queue[0]
    if p == -1:
        queue = queue[1:]
        continue
    if p not in searched:
        searched.add(p)
    for i in actions:
        q = action(p, i)
        if q not in searched and q not in queue:
            queue.append(q)
    queue = queue[1:]
            

print(sum(searched))





