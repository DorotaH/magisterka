N = int(input())
A = list(map(int, input().split()))
A.insert(0, 0)
B = [A[i] - i for i in range(N + 1)]
B.pop(0)
B = sorted(B)
if N % 2 == 1:
    b = B[N // 2]
    cnt = sum(abs(B[i] - b) for i in range(N))
else:
    b1 = B[N // 2 - 1]
    cnt1 = sum(abs(B[i] - b1) for i in range(N))
    b2 = B[N // 2]
    cnt2 = sum(abs(B[i] - b2) for i in range(N))
    cnt = min(cnt1, cnt2)
print(cnt)
