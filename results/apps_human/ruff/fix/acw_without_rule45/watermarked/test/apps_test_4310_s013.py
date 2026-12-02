l = sorted(list(map(int, input().split())))

ans = sum(l[i + 1] - l[i] for i in range(len(l) - 1))
print(ans)
