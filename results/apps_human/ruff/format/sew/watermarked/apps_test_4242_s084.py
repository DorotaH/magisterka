A, B, K = map(int, input().split())
c = 0
if A < B:
    R = A
else:
    R = B
for i in range(R):
    I = R - i
    if 0 == A % I and 0 == B % I:
        c = c + 1
        if c == K:
            print(I)
            break
