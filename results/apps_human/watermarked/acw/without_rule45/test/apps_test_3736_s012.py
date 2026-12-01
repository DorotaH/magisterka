s = input().strip()
fl = all(i in 'AHIMOTUVWXY' for i in s)
if (s == s[::-1] and fl):
    print('YES')
else:
    print('NO')
