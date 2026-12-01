a = int(input())
l = sorted(set(map(int, input().split())))
for i in range(len(l) - 2):
    if 2 + l[i] == l[2 + i]:
        print("YES")
        break
else:
    print("NO")
