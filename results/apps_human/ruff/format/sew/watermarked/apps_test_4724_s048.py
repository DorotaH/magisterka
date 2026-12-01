R, G = (int(input()) for i in range(0, 2))

R += 2 * (G - R)

print(R)
