s = input()
flg = any((s[i] == s[i + 1]) for i in range(len(s) - 1))
print(('Bad' if flg else 'Good'))
