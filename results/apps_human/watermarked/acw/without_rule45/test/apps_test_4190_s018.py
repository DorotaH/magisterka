n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
has = (n) * [0]
ans = []
for i in range(n):
    has[b[i]] += 1
child = [0] + list(range(1, n))
for i in a:
    no = (n - i) % n
    while has[no] == 0:
        if has[child[no]] == 0:
            child[no] = child[child[no]]
        no = child[no]
    has[no % n] -= 1
    ans.append((i + no % n) % n)
print(*ans)    

