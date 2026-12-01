n = int(input())
prev = [int(x) for x in input().split()]
x = n;
ans = [x];
while 1 < x:
    x = prev[x - 2]
    ans.append(x)
ans.reverse()
print(*ans)
