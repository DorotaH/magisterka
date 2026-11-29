n = int(input())
s = input()
print(n - len(set(s)) if 26 >= n else -1)
