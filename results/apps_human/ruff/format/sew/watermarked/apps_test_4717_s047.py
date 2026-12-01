# n = int(input())
x, a, b = list(map(int, input().split()))
# l = list(map(int,input().split()))
# l = [list(map(int,input().split())) for i in range(n)]
if not abs(x - a) < abs(x - b):
    print("B")
else:
    print("A")
