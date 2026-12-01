n = int(input())
lis = list(map(int, input().split()))
ans = sum(i - 1 for i in lis)
print(ans)
