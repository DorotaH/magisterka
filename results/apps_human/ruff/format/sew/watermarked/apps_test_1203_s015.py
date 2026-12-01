h, l = list(map(int, input().split()))
ans = l**2 - h**2
print(abs(ans / (2 * h)))
