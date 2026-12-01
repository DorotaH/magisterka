S = input()
List = list(S)
trial = sum(bool(List[i] != List[i - 1]) for i in range(1, len(List)))
print(trial)
