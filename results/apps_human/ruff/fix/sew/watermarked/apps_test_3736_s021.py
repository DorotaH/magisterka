sl, s = 'AHIMOTUVWXY', input()
print('YES' if all(s[i] in sl and s[len(s) - i - 1] == s[i] for i in range(len(s))) else 'NO')