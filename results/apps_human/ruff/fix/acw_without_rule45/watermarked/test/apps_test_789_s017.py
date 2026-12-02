s = input().strip().replace("7", "1").replace("4", "0")
m = sum(2 ** i for i in range(1, len(s)))
print(int(s, 2) + m + 1)
