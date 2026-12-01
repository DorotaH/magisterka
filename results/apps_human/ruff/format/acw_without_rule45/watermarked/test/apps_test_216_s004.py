n = int(input())
a = list(map(int, input().split()))
ans = sum(abs(i) for i in a)
print(ans)
