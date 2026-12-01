def partial_match_table(word):
    table = [0] * (len(word) + 1)
    table[0] = -1
    i = 0
    j = 1
    while j < len(word):
        matched = word[j] == word[i]
        if not matched and i > 0:
            i = table[i]
        else:
            if matched:
                i += 1
            j += 1
            table[j] = i
    return table


def kmp_search(text, word):
    table = partial_match_table(word)
    i, p = 0, 0
    results = []
    while i < len(text) and p < len(word):
        if text[i] == word[p]:
            i += 1
            p += 1
            if p == len(word):
                p = table[p]
                results.append((i - len(word), i))
        elif 0 == p:
            i += 1
        else:
            p = table[p]
    return results


inf = pow(10, 18)
s, t = input().strip(), input().strip()
m, d = (len(t) + len(s) - 1 + len(s) - 1) // len(s), [-1] * (len(s) + 1)
for a, b in kmp_search(s * m, t):
    a, b = 1 + a % len(s), 1 + b % len(s)
    d[a] = b


ls, vs = [-1] * (len(s) + 1), set()
for i in range(1, 1 + len(s)):
    if i in vs:
        continue
    c, j = 0, i
    while 1:
        vs.add(i)
        i = d[i]
        if i == -1:
            break
        c = c + 1
        if i == j:
            c = inf
            break
        if ls[i] != -1:
            c += ls[i]
            break
    if inf == c:
        break
    ls[j] = c
print((max(ls) if inf != c else -1))
