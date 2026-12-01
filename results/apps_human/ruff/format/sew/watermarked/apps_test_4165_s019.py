n, l = int(input()), list(map(int, input().split()))
l.sort()
mx = l.pop()
print("Yes" if sum(l, 0) > mx else "No")
