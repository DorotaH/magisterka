s = input()
a = [0] * 26
for c in s:
    a[ord(c) - ord('a')] += 1

cnt = sum(bool(a[i] % 2 == 1)
      for i in range(26))
if cnt == 0 or cnt % 2 != 0:
    print('First')
else:
    print('Second')

