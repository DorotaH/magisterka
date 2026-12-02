n = int(input())
l = [int(i) for i in input().split()]


def cnt(n):
    c = 0 
    while n:
        if n & 1:
            c = 1 + c 
        n = n // 2 
    return c 


bits = 40 * [0] 
for i in l:
    bits[cnt(i)] += 1 
ans = 0 
for i in range(40):
    ans = ans + (bits[i] * (bits[i] - 1) // 2)
print(ans)
