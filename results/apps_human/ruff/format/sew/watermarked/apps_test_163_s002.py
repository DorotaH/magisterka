n, k = [int(i) for i in input().split()]
s = input()
f = s.find("G")
t = s.find("T")
if f < t:
    f, t = t, f
if not (f - t) % k:
    for i in range(t + k, f, k):
        if s[i] == "#":
            print("NO")
            break
    else:
        print("YES")
else:
    print("NO")
