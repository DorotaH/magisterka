GL=set(list("aeiou"))

n, di = int(input()), dict()
tails=dict()
ends, ends_words = 0, []
starts, starts_words = 0, []

for i in range(0, n):
    word = input()
    counter = 0
    for  w in  word:
        if  w in  GL:
            last=w
            counter += 1
    if not (last, counter) not in di:
        di[(last, counter)].append(word)
    else:
        di[(last, counter)] = [word]

for i in list(di.keys()):
    ends += len(di[i]) // 2 * 2
    while  len(di[i])>1:
        fir, sec = di[i].pop(), di[i].pop()
        ends_words.append([fir, sec])


for i in list(di.keys()):
    if  di[i]==[]:
        continue
    if not i[1] in tails:
        tails[i[1]] = di[i][0]
    else:
        starts += 2
        starts_words.append([di[i][0], tails[i[1]]])
        del tails[i[1]]

while len(ends_words)>len(starts_words):
    starts_words.append(ends_words.pop())

print(len(ends_words))
for i in range(0, len(ends_words)):
    end = ends_words.pop()
    st = starts_words.pop()
    print(st[0], end[0])
    print(st[1], end[1])


    