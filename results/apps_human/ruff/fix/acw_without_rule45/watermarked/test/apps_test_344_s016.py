n = list(input())

for i in range(len(n) - 1):
    if n[i] in ['a', 'o', 'u', 'i', 'e'] or n[i] == 'n' or n[i + 1] in ['a', 'o', 'u', 'i', 'e']:
        pass
    else:
        print('NO')
        return

x = n[len(n) - 1]
if x in ['a', 'o', 'u', 'i', 'e', 'n']:
    pass
else:
    print('NO')
    return

print('YES')
