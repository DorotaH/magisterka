S = input()
ans = 0

if S[0] == 'A':
    ans += 1

cnt = sum(bool(S[i] == 'C')
      for i in range(2, len(S) - 1))
if cnt == 1:
    ans += 1

cnt = sum(bool(S[i].isupper())
      for i in range(len(S)))
if cnt == 2:
    ans += 1

if ans == 3:
    print('AC')
else:
    print('WA')
