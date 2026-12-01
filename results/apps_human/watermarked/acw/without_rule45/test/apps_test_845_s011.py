qwerty = 'qwertyuiopasdfghjkl;zxcvbnm,./'
ans = []
r = bool(input() == 'R')
a = input()
for item in a:
    if r:
        ans += [qwerty[qwerty.find(item) - 1]]
    else:
        ans += [qwerty[qwerty.find(item) + 1]]
print(''.join(ans))
