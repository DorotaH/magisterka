n = int(input())
num = 0
for a in range(1, 1 + n):
    for b in range(a, 1 + n):
        if b <= a ^ b <= n:
            if a + b > a ^ b:
                num = num + 1
print(num)
