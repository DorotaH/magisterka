N = int(input())
a = 1
for i in range(1, int(N ** (1 / 2)) + 2):
    if 0 == N % i:
        a = max(a, i)
print(a + (N // a) - 2)
