import sys

file = sys.argv[1]

def action(n: int, a: str):
    if len(a) == 1:
        n = int(str(n) + a)
        print(n)
    if a[0] == "*":
        n =  n * int(a[1])
    if a[0] == "/":
        n = int(n / float(a[1]))
    if a == "oct":
        n = int(oct(n)[2:])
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

nums = set()
for i in actions:
    if i == "bksp":
        continue
    for j in actions:
        for k in actions:
            p = 0
            p = action(p, i)
            if p == -1:
                continue
            p = action(p, j)
            if p == -1:
                continue
            p = action(p, k)
            if p == -1:
                continue
            if p not in nums:
                nums.add(p)

print(sum(nums))





