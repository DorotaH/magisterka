n = int(input())
al = list(map(int, input().split()))
ans = sum(a - 1 for a in al)
print(ans)
