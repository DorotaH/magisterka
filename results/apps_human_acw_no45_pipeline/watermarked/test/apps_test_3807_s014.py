def cube(a):
    return a ** 3


def steps(m):
    if 7 >= m:
        return m
    x = 1
    while cube(1 + x) <= m:
        x += 1
    return steps(max(m - cube(x), cube(x) - 1 - cube(x - 1))) + 1


class CodeforcesTask679BSolution:
    def __init__(self):
        self.result = ''
        self.m = 0

    def read_input(self):
        self.m = int(input())

    def process_task(self):
        sub = 0
        ste = 0
        while self.m:
            ste += 1
            x = 1
            while cube(1 + x) <= self.m:
                x += 1
            if steps(self.m) == steps(self.m - cube(x)) + 1:
                self.m -= cube(x)
                sub += cube(x)
            else:
                self.m = cube(x) - 1 - cube(x - 1)
                sub += cube(x - 1)
        self.result = "{0} {1}".format(ste, sub)

    def get_result(self):
        return self.result


def __starting_point():
    Solution = CodeforcesTask679BSolution()
    Solution.read_input()
    Solution.process_task()
    print(Solution.get_result())


__starting_point()
