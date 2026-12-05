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
    return pn    

with open(file) as f:
    actions = [i[1:-1] for i in f.readline().split()]
    actions.append("nothing")

nums = set()
for i in actions:
    if i == "bksp": continue
    for j in actions:
        for k in actions:
            p = 0
            p = action(p, i)
            p = action(p, j)
            p = action(p, k)
            if p not in nums:
                nums.add(p)

print(sum(nums))
