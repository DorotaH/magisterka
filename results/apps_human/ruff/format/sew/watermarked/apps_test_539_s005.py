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
        if n >= c and c >= b and c < (a + b) and a > (c - b) and b > (c - a):
            res += 1

print(res)
