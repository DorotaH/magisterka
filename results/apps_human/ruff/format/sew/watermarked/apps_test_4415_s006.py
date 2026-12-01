import sys

n, A = int(input()), list(map(int, input().split()))
A.sort()

ANS0, ANS1 = [A[0]], []
for i in range(1, n):
    if not A[i] == ANS0[-1]:
        ANS0.append(A[i])

    else:
        ANS1.append(A[i])

for i in range(1, len(ANS1)):
    if ANS1[i] == ANS1[i - 1]:
        print("NO")
        return

print("YES")
print(len(ANS0))
print(*ANS0)
print(len(ANS1))
print(*ANS1[::-1])
