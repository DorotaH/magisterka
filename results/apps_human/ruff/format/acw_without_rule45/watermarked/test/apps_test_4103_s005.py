N, B, A = list(map(int, input().split()))
maxA = A
S = [int(a) for a in input().split()]

for i in range(N):
    # print(B, A)
    s = S[i]
    if B + A == 0:
        print(i)
        break
    else:
        if 0 < s and maxA > A and B > 0:
            B -= 1
            A += 1
        elif 0 < A:
            A -= 1
        else:
            B -= 1
else:
    print(N)
