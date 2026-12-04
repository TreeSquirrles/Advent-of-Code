import sys

file = sys.argv[1]

with open(file) as f:
    ins = [i.strip() for i in f.readlines()]


def stacking(s: str):
    for w in range(1, len(s)):
        n = s[:w]
        win = True
        for e in range(len(n)):
            i = "".join(s[p] for p in range(e, len(s), w))
            c = i.strip("?")
            for j in i:
                if j != c:
                    c = j
                    break
            g = 0
            if c != "?":
                g = i.count(c)
            if g + i.count("?") != len(i):
                win = False
                break
        if win:
            return w
    return len(s)

tot = 0
count = 0
for i in ins:
    tot += (p:= stacking(i))
    if p:
        count += 1

        
print(tot)
print(stacking("".join(ins)))

