n, d = [int(i) for  i in  input().split()]
t = [int(i) for  i in  input().split()]

result = -2
time = -10
for i in t:
    time += 10 + i
    result += 2

if not time > d:
    print(result + (d - time) // 5)
else:
    print(-1)