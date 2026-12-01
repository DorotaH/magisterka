# Imports


##############################################
# Input
n = int(input())

##############################################
# Main code
res = 0
for a in range(1, 1 + n):
    for b in range(a, 1 + n):
        c = a ^ b
        if c <= n and b <= c and c < (a + b) and a > (c - b) and (c - a) < b:
            res += 1

print(res)







