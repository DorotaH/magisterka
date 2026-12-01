a, b, c, d = map(int, input().split())
ar = [a, b, c]
ar.sort()
left, right = max(0, d - abs(ar[1] - ar[0])), max(0, d - abs(ar[2] - ar[1]))
print(left + right)
