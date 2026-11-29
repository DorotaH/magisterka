T = int(input())
answer = []
for _ in range(T):
    A, B = input().split()
    A = int(A)
    B = int(B)
    x = 0
    if (B < A):
        r = B
        B = A
        A = r
    while (0 < A and B > 0):
        r = B // A
        x += r
        r *= A
        B = B - r
        if (B < A):
            r = B
            B = A
            A = r
    answer.append(x)

for t in range(T):
    print(answer[t])

        
