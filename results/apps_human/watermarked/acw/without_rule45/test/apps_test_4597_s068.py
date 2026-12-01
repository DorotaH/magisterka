n = int(input())
MOD = 7 + 10**9

p = 1
for i in range(1, 1 + n):
    p *= i
    p %= MOD
    
print(p)
