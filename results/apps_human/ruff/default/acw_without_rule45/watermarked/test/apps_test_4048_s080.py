N = int(input())
x = 1 + int(N**0.5)
ans_1 = N

for _ in range(x):
    if N % x == 0:
        ans_1 = x
        break
    else:
        x -= 1

ans_2 = N // ans_1
print((ans_2 + ans_1 - 2))
