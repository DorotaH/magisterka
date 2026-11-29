_, X = [int(x) for x in input().split()]
s = [int(x) for x in input().split()]

o = len(s)
s = [x for x in s if 0 <= x]

acc = o - len(s)

if X in s:
    acc += 1
s = [x for x in s if X > x]

acc += X - len(s)

print(acc)
