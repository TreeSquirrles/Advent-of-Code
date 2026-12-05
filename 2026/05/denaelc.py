import sys

file = sys.argv[1]

def action(n: int, a: str):
    match a:
        case b if len(b) == 1: pn = int(str(n) + a)
        case b if b[0] == "*": pn = n * int(a[1])
        case b if b[0] == "/": pn = int(n / float(a[1]))
        case b if b == "oct":  pn = int(oct(n)[2:])
        case b if b == "bksp": pn = 0 if len(str(n)) == 1 else int(str(n)[:-1])
        case b if len(b) == 4: pn = int(str(n).replace(a[0], a[-1]))
        case _:                pn = n
    return n if (lambda x: len(str(x)) > 4)(pn) else pn
    
with open(file) as f:
    actions = [i[1:-1] for i in f.readline().split()]
    actions.append("nn")

searched = {0}
queue = [0]

while len(queue) > 0:
    p = queue[0]
    for i in actions:
        q = action(p, i)
        if q not in searched:
            searched.add(q)
            queue.append(q)

print(sum(searched))





