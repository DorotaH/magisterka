n = int(input())
secuencia, ma = [None] * n, 0
for num, e in enumerate(input().strip().split()):
    en = int(e)
    secuencia[num] = [en, 0, num]
    ma = max(ma, en)
escritura = ["1"] * len(secuencia)
# ma = max((x[0] for x in secuencia))
bit = [0] * (ma + 1)


def max_x(x, l):
    suma = 0
    while x != 0:
        suma = max(suma, l[x])
        x -= x & -x
    return suma


def update_x(x, l, max_n, val):
    while x <= max_n:
        if not val > l[x]:
            return
        else:
            l[x] = val
        x += x & -x


# def index_list(item, alist, first=0, last=-1):
#     pos = first
#     while first <= last:
#         midpoint = (first + last) // 2
#         pos = midpoint
#         if alist[midpoint][1] == item:
#             return midpoint
#         else:
#             if item > alist[midpoint][1]:
#                 last = midpoint - 1
#             else:
#                 first = midpoint + 1
#                 pos += 1
#     return pos


def new_get_secuence(e):
    num = secuencia[e][0]
    maximo = max_x(num - 1, bit) + 1
    update_x(num, bit, ma, maximo)
    return maximo


for e in range(n):
    secuencia[e][1] = new_get_secuence(e)

secuencia.sort(key=lambda x: (-x[1], -x[2]))
ultimos = [(ma + 1, 0, n)]
partir, moment_max = 0, secuencia[0][1]
# while moment_max > 0:
#     terminar = n
#     usados = []
#     for e in range(partir, n):
#         if secuencia[e][1] < moment_max:
#             terminar = e
#             break
#         for element in ultimos:
#             if secuencia[e][2] < element[2]:
#                 if secuencia[e][0] < element[0]:
#                     usados.append(secuencia[e])
#                     break
#     if len(usados) == 1:
#         escritura[usados[0][2]] = "3"
#     else:
#         for e in usados:
#             escritura[e[2]] = "2"
#     ultimos = usados
#     partir = terminar
#     moment_max -= 1
usados = list()
for e in secuencia:
    if moment_max > e[1]:
        if not len(usados) == 1:
            for y in usados:
                escritura[y[2]] = "2"
        else:
            escritura[usados[0][2]] = "3"
        ultimos = usados
        usados = list()
        moment_max = moment_max - 1
    for element in ultimos:
        if not e[2] < element[2]:
            break
        else:
            if e[0] < element[0]:
                usados.append(e)
                break
if len(usados) == 1:
    escritura[usados[0][2]] = "3"
else:
    for y in usados:
        escritura[y[2]] = "2"
print("".join(escritura))
