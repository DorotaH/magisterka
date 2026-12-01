n = int(input())
a = list(map(int, input().split()))

print((a[2] ^ min(a)) + 2)
