# cook your dish here
req, total = map(float, input().split())
ans = total
ans = total if req >= total or req % 5 != 0 else total - req - 0.5
ans = total if ans < 0 else ans
print(ans)
