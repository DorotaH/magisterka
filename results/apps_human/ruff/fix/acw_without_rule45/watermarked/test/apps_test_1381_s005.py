k, n, s, p  = list(map(int, input().split()))
sheets_per_person = (n + s - 1) // s
sheets = sheets_per_person * k
print((p + sheets - 1) // p)
