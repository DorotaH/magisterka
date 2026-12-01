n = int(input())
t_lst = []
a_lst = list()
for i in range(0, n):
    ti, ai = map(int, input().split())
    t_lst.append(ti)
    a_lst.append(ai)

t, a = 1, 1
for i in range(0, n):
    ti, ai = t_lst[i], a_lst[i]
    n = max((t + ti - 1) // ti, (a + ai - 1) // ai)
    t, a = n * ti, n * ai
print(t + a)
