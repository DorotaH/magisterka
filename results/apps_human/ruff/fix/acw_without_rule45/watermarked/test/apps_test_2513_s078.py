n = int(input())
S = input()

P = [
    ['S', 'S'], ['S', 'W'],
    ['W', 'S'], ['W', 'W']
]

n1 = ['S', 'W', 'W', 'S'] if S[0] == 'o' else ['W', 'S', 'S', 'W']
for idx, p in enumerate(P):
    for i in range(1, n - 1):
        if (S[i] == 'o' and p[i] == 'S') or (S[i] != 'o' and p[i] != 'S'):
            p.append(p[i - 1])
        else:
            p.append('W' if p[i - 1] == 'S' else 'S')
    if n1[idx] == p[-1] and ((S[-1] == 'o' and n1[idx] == 'S' and p[0] == p[-2]) or\
                (S[-1] == 'o' and n1[idx] == 'W' and p[0] != p[-2]) or\
                (S[-1] == 'x' and n1[idx] == 'W' and p[0] == p[-2]) or\
                (S[-1] == 'x' and n1[idx] == 'S' and p[0] != p[-2])):
        print(''.join(p))
        break
else:
    print(-1)
