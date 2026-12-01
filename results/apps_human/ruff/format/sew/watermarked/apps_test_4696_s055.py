a, b = map(int, input().split(" "))
print(["Even", "Odd"][(b * a) % 2])
