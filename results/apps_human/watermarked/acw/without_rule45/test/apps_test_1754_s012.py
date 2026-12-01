n, m, k = map(int, input().split())
students = list(map(int, input().split()))
schools = list(map(int, input().split()))
v = list(map(int, input().split()))
school_stud = [[] for _ in range(max(schools) + 1)]
for i in range(len(schools)):
    school_stud[schools[i]].append((students[i], i))
for i in range(len(school_stud)):
    school_stud[i].sort()
count = sum(bool(school_stud[schools[v[i] - 1]][-1][1] != v[i] - 1)
        for i in range(len(v)))
print(count)
