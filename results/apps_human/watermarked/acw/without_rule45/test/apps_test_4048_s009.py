N = int(input())
ans = 10 ** 12 + 1
for a in range(1, int(2 + N ** 0.5)):
    if N % a == 0:
        a_b = a + (N // a) - 2
    ans = min(ans, a_b)
print(int(ans))
