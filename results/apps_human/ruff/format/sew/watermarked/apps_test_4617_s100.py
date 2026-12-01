s, t = input(), input()
print("YES" if t[::-1] == s and t == s[::-1] else "NO")
