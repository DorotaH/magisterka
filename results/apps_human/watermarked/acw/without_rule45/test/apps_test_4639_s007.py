def go():
    n, k = map(int, input().split())
    x = 1
    for i in range(n - 2, -1, -1):
        if k > n - 1 - i:
            k -= n - 1 - i
        else:
            ans = ['a'] * n
            ans[i] = 'b'
            ans[n - k] = 'b'
            return ''.join(ans)


# x,s = map(int,input().split())
t = int(input())
ans = [str(go()) for _ in range(t)]
print('\n'.join(ans))
