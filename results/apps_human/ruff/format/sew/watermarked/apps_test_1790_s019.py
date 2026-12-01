n = int(input())
A = {}
B = dict()
for i in range(n):
    if not A:
        A = set(list(map(int, input().split()))[1:])
    else:
        B = set(list(map(int, input().split()))[1:])
        A &= B
print(" ".join(map(str, A)))
