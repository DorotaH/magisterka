n = 0
m = 0
MaxP, A = 0, [0] * 100
B, MaxV = [0] * 100, -99999999999999999999999999999999999999
n, m = map(int, input().split())
A, B = list(map(int, input().split())), list(map(int, input().split()))
for i in range(n):
    for j in range(0, m):
        if MaxV < B[j] * A[i]:
            MaxP = i
            MaxV = B[j] * A[i]

MaxV = -99_999_999_999_999_999_999_999_999_999_999_999_999_999
for i in range(n):
    if i != MaxP:
        for j in range(m):
            if MaxV < A[i] * B[j]:
                MaxV = B[j] * A[i]

print(MaxV)
