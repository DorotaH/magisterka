a, r = [
    'qwertyuiop',
    'asdfghjkl;',
    'zxcvbnm,./'
    ], [
    ' qwertyuiop',
    ' asdfghjkl;',
    ' zxcvbnm,./'
    ]
l, s = [
    'wertyuiop',
    'sdfghjkl;',
    'xcvbnm,./'
    ], input().strip()
str, ans = input().strip(), []
if not s == 'L':
    for i in str:
        for j in range(3):
            if i in a[j]:
                ans.append(r[j][a[j].find(i)])
                break
else:
    for i in str:
        for j in range(3):
            if i in a[j]:
                ans.append(l[j][a[j].find(i)])
                break
print(''.join(ans))