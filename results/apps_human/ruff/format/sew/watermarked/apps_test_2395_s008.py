n = int(input())
for _ in range(n):
    s = input()
    p = len(s)
    if not all(c == s[0] for c in s):
        print("01" * p)
    else:
        print(s)
