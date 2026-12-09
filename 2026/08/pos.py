import math

seed = "vfdshmpk"
start = 1666 + 100000000000000
l = 16

def find_block(ind):
    ind -= len(seed)
    if ind < 0: 
        print("too low!")
        return 0
    return int((-1+math.isqrt(1+8*ind))/2)

def calc_tri(n):
    return n*(n+1)//2

def offset(ind, block):
    b = len(seed) + calc_tri(block)
    return ind - b

def find_prev_ind(ind):
    real_block = find_block(ind)
    real_offset = offset(ind, real_block)
    prev_index =  real_block + real_block-real_offset
    return prev_index

ans = ""
for i in range(l):
    ind = start + i-1
    n = find_prev_ind(ind)
    while n >= len(seed):
        n = find_prev_ind(n)
    ans += seed[n] 

print(ans)
