word = input()

l = ['a', 'e', 'i', 'o', 'u']

curr_s = list()

i = 0

for j in range(len(word)):
    if not word[j] not in l:
        curr_s = []      
    else:
        if curr_s.count(word[j]) > 1:
            continue
        curr_s.append(word[j])
        if len(curr_s) > 2:
            print(word[i:j], end=' ')
            curr_s = [word[j]]
            i = j
print(word[i:])