seed = "abcde"
total = 60+ 8
start = 60
l = 8

i = 1
while len(seed) < total:
    s = i-1
    h = ""
    for p in range(i):
        h += seed[s+p]
    i+=1 
    seed += h[::-1]

print(seed[start-1:start+l-1])
    
