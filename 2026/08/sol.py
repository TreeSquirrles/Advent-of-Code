seed = "vfdshmpk"
start = 1666 + 100000000000000
total = start + 16
l = 16

i = 1
while len(seed) < total:
    s = i-1
    h = ""
    for p in range(i):
        h += seed[s+p]
    i+=1 
    seed += h[::-1]
    print(total - len(seed))

print(seed[start-1:start+l-1])
