A, B, C = map(int, input().split())
if int(B / A) <= C:
    ans = int(B / A)
else:
    ans = C
print(ans)
