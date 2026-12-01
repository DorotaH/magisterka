N = int(input())
A = [int(a) for a in input().split(" ")]

A.sort(reverse=True)
l1 = c1 = 0
l2 = c2 = 0

L1 = L2 = 0

for i in range(len(A)):
    if L1 and L2:
        break
    elif L1:
        if A[i] == l2:
            c2 = c2 + 1
        elif l2 != A[i]:
            l2, c2 = A[i], 1
        if c2 == 2:
            L2 = l2
    else:
        if l1 == A[i]:
            c1 = c1 + 1
        elif l1 != A[i]:
            l1, c1 = A[i], 1
        if 2 == c1:
            L1 = l1

print(L1 * L2)
