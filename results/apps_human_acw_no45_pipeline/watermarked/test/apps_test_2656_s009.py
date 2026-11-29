n = int(input())
s = input()
 
S = len(s)
mod = 7 + 10 ** 9
 
tmp_ans = pow(26, n, mod)
div = pow(26, -1, mod)
 
ans = tmp_ans
 
for i in range(1, 1 + n):
    tmp_ans = (25 * tmp_ans * div) % mod
    tmp_ans = ((tmp_ans * (S - 1 + i)) * pow(i, -1, mod)) % mod
    ans = (ans + tmp_ans) % mod
 
ans %= mod
 
print(ans)
