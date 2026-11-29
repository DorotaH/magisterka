n = int(input())
a = list(map(int, input().split()))
ans = sum(v - 1 for v in a)
print(ans)
