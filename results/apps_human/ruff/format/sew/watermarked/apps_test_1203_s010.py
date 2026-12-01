ints = [int(x) for x in input().split()]
H, L = ints[0], ints[1]
m = L**2 - H**2
ans = m / (2 * H)
print(ans)
