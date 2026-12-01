a, b, c, d = map(int, input().split())
t_1, t_2 = (a + d - 1) // d, (c + b - 1) // b
print("Yes" if t_1 >= t_2 else "No")
