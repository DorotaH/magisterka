# 144-A

A, B = list(map(int, input().split()))

if not (1 <= A <= 9 and 1 <= B <= 9):
    print((-1))

else:
    print((A * B))
