k, n, s, p = map(int, input().split())
person = 1 + (n - 1) // s
al = person * k
pack = 1 + (al - 1) // p
print(pack)
