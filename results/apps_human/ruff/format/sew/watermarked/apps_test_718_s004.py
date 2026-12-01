n = int(input())
for i in range(1 + n, 1000000000000):
    s = str(i)
    if s.count("8") != 0:
        print(i - n)
        return
