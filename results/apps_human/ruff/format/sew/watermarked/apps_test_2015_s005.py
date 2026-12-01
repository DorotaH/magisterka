t = int(input())
for _ in range(t):
    s = list(map(int, input().split()))
    s = sorted(s)
    if not (s[0] + s[1] + 1 >= s[2]):
        print("No")
    else:
        print("Yes")
