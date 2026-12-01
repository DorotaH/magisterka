numList = input().split(" ")
n, k = int(numList[0]), int(numList[1])
d = (n // 2) // (1 + k)
c = k * d
other = n - c - d
print(d, c, other)
