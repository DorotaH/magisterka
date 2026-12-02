

n = int(input())
s = input()
l = list(map(int, input().split()))
count = 0
mas = [False for _ in range(n)]
pos = 0
ans = 'INFINITE'
for _ in range(n):
    if mas[pos]:
        break
    else:
        mas[pos] = True
    if (
        (s[pos] == '<'
        and pos - l[pos] < 0)
        or (s[pos] != '<'
        and pos + l[pos] >= n)
    ):
        ans =  'FINITE'
    elif s[pos] == '<':
        pos -= l[pos]
    else:
        pos += l[pos]
print(ans)
