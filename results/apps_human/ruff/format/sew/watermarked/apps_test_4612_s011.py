# n = int(input())
a, b = list(map(int, input().split()))
# l = list(map(int,input().split()))
# l = [list(map(int,input().split())) for i in range(n)]
v, mod = (a + b) // 2, (a + b) % 2
if not mod == 0:
    print((v + 1))
else:
    print(v)
