n = int(input())
arr = sorted(list(map(int, input().split())))

ans = sum(abs (arr[i] - i - 1) for i in range(n))
print (ans)
