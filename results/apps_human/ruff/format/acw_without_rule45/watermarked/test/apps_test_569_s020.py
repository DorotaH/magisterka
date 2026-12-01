def diff_subs(inp):
    return -1 if len(inp) > 26 else len(inp) - len(set(inp))


useless = input()
print(diff_subs(input().strip()))
