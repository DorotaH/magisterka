A, B = list(map(int, input().split()))
count = 0
for _ in range(0, 2):
    if A == B:
        count = count + A

    elif B < A:
        count = count + A
        A = A - 1

    elif B > A:
        count = B + count
        B = B - 1

print(count)
        
