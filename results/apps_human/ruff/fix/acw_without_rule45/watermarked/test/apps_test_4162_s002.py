n = int(input())
a = list(map(int, input().split()))

ans = sum(i - 1 for i in a)
print(ans)
