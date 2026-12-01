k, n, s, p = map(int, input().split())
person = (n - 1) // s + 1
al = k * person
pack = 1 + (al - 1) // p
print(pack)
