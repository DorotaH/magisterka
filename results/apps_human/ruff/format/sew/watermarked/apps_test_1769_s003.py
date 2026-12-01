A = int(input())
B = int(input())
N = A + B + 1
i = 0
c = [0] * N
while A > i:
    c[i] = str(i + 1)
    i = i + 1
c[i] = str(N)
i = i + 1
while N > i:
    c[i] = str(N - i + A)
    i = i + 1
print(" ".join(c))
