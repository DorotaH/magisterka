n, x = map(int, input().split())
arr = list(map(int, input().split()))
ans = sum((x > i) for i in arr)
ans = x - ans
if x in list(arr):
    ans = ans + 1
print(ans)
