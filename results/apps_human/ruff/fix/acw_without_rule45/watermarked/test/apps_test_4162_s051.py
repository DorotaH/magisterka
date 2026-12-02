N = int(input())
a = list(map(int, input().split()))

ans = sum(x - 1 for x in a)
print(ans)
