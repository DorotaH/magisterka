s = list(map(int, input().split()))
s.sort(reverse=True)
print(10 * s[0] + s[1] + s[2])
