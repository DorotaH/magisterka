a, b = list(map(int, input().split()))
a_l, b_l = list(map(int, input().split()))

ans = (b - b_l) * (a - a_l)
print(ans)
