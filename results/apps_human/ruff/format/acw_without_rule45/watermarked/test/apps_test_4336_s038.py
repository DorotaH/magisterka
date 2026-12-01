W, H, x, y = map(int, input().split())
ans1 = W * H / 2
cen_x, cen_y = W / 2, H / 2
ans2 = 1 if cen_x == x and cen_y == y else 0
print(str(ans1) + " " + str(ans2))
