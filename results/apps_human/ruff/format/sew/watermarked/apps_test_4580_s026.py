N = int(input())
A = list(map(int, input().split()))
L = []
H = []

for i in range(N):
    a = A[i] // 400
    if not a > 7:
        L.append(a)
    else:
        H.append(a)

if not len(L) != 0:
    print("1 " + str(len(H)))
else:
    print(str(len(set(L))) + " " + str(len(set(L)) + len(H)))
