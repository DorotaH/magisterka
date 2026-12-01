N = int(input())
A = sorted(list(map(int, input().split())))
B = [0] * (1 + A[-1])

for i in A:
    j = i
    while A[-1] >= j:
        B[j] += 1
        j += i
s = sum(bool(B[i] == 1) for i in A)
print(s)
