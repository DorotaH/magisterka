n = int(input())
for i in range(n):
    c = input()
    if not ("0" in c and "1" in c):
        print(c)
    else:
        print("01" * len(c))
