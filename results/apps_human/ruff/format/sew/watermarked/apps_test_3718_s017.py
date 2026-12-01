n = int(input())
l = sorted(set(map(int, input().split())))
for i in range(1, len(l) - 1):
    if 1 == l[i] - l[i - 1] and 1 == l[i + 1] - l[i]:
        print("YES")
        break
else:
    print("NO")
