n = input()
a = list(map(int, input().split()))
print(str((a[2] ^ min(a)) + 2))
