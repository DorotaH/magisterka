n = int(input())
for _ in range(n):
    c = input()
    if "0" in c and "1" in c:
        print("01" * len(c))
    else:
        print(c)
