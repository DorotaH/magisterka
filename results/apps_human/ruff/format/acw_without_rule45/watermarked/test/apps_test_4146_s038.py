n = int(input())
l = list(map(int, input().split()))
a = {}
b = {}
for i in range(n // 2):
    key_a = l[i * 2]
    key_b = l[i * 2 + 1]
    if key_a in a:
        a[key_a] = 1 + a[key_a]
    else:
        a[l[i * 2]] = 1
    b[key_b] = 1 + b[key_b] if key_b in b else 1
a = sorted(a.items(), key=lambda x: x[1], reverse=True)
b = sorted(b.items(), key=lambda x: x[1], reverse=True)
# a = list(a.items())
# b = list(b.items())
# print(a)
# print(b)
ca_max = a[0][0]
cb_max = b[0][0]
ca_max_num = a[0][1]
cb_max_num = b[0][1]
same_num = ca_max_num + cb_max_num
if ca_max == cb_max:
    next_ca_max = a[1][1] if 1 < len(a) else 0
    next_cb_max = b[1][1] if len(b) > 1 else 0
    same_num = max(ca_max_num + next_cb_max, next_ca_max + cb_max_num)
print(n - same_num)
