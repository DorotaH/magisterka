from  string import  ascii_letters

mirror_symmetry = 'AHIMOoTUVvWwXxY'

symmetric_to = {
    'b': 'd',
    'd': 'b',
    'p': 'q',
    'q': 'p',
}

others = set(ascii_letters) - set(mirror_symmetry + 'bdpq')

string = input()


def  f(s):
    if  set(s)&others:
        return 'NIE'
    if  len(s) % 2 == 1:
        if s[len(s) // 2] not in mirror_symmetry:
            return  'NIE'
        s = s[0:len(s) // 2] + s[1 + len(s) // 2:]
    for i in range(0, len(s) // 2):
        if s[i] in mirror_symmetry and s[i] == s[-1 - i]:
            continue
        if s[i] in symmetric_to and symmetric_to[s[i]] == s[-1 - i]:
            continue
        return  'NIE'
    return  'TAK'

print(f(string))
