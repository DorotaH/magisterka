n = int(input())
s = input()
num = sum(bool(s[i] != s[i - 1])
          for i in range(1, n)) + 1
print(min(n, 2 + num))
