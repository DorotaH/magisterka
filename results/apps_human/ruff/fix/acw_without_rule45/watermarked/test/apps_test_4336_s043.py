W, H, X, Y = map(int, input().split())
ans_1 = (W * H) / 2
f"{0.01:.5f}"
ans_2 = 0
if W / 2 == X and H / 2 == Y:
  ans_2 = 1
print(f"{ans_1:.7f}", ans_2)
