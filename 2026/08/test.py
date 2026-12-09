import math

seed = "vfdshmpk"
start = 1666 + 100000000000000
l = 16

def find_block(ind):
    ind -= len(seed)
    if ind < 0: 
        print("too low!")
        return 0
    return int((-1+math.isqrt(1+8*ind))/2)+1

def calc_tri(n):
    return n*(n+1)//2

def offset(ind, block):
    b = len(seed) + calc_tri(block-1)
    return ind - b

def find_prev_ind(ind):
    real_block = find_block(ind)
    real_offset = offset(ind, real_block)
    prev_index =  real_block-1 + (real_block-1-real_offset)
    return prev_index

def test_num(n):
    print(f"num: {n}\nblock: {find_block(n)}\noffset: {offset(n, find_block(n))}\nprev ind: {find_prev_ind(n)}\n")
test_num(5)
test_num(6)
test_num(7)
test_num(8)
test_num(9)
test_num(10)

ans = ""
for i in range(l):
    ind = start + i-1
    n = find_prev_ind(ind)
    while n >= len(seed):
        n = find_prev_ind(n)
    ans += seed[n] 

print(ans)
