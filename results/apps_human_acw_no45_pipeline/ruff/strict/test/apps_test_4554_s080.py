# n = int(input())
w, a, b = list(map(int, input().split()))
# l = list(map(int,input().split()))
# l = [list(map(int,input().split())) for i in range(n)]

ans = max(0, b - (a + w)) if a <= b else max(0, a - (w + b))
print(ans)
