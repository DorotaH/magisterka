T = int(input())
for _ in range(T):
    s = input()
    if not (s.count("0") == 0 or s.count("1") == 0):
        print("01" * len(s))
    else:
        print(s)
