n, a = int(input()), list(map(int, input().split()))

tmp_max, tmp_min = max(a), min(a)

ans = tmp_max - tmp_min

print(ans)
