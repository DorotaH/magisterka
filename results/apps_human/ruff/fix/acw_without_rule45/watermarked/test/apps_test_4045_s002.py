n = int(input())
a = input()
b = input()

arr = list()
arr.extend(
    (
        'abc' * n,
        'acb' * n,
        'a' * n + 'b' * n + n * 'c',
        'a' * n + n * 'c' + 'b' * n,
    )
)
arr.extend(('b' * n + 'a' * n + n * 'c', 'b' * n + n * 'c' + 'a' * n))
arr.extend((n * 'c' + 'a' * n + 'b' * n, n * 'c' + 'b' * n + 'a' * n))
flag = False
for s in arr:
    if s.find(a) == -1 and s.find(b) == -1:
        print("YES")
        print(s)
        flag = True
        break
if not flag:
    print("NO")
