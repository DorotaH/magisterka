R, G = (int(input()) for _ in range(2))

R += (G - R) * 2

print(R)
