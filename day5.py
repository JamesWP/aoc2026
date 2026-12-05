
def parse(data):
    data = data.split(" ")

    def f(p):
        assert p[0] == '['
        if p[1] in "0123456789" and p[2] == ']':
            num = int(p[1])
            return lambda a: a*10 + num
        elif p[1] == '*' and p[2] in "0123456789" and p[3] == ']':
            num = int(p[2])
            return lambda a: a*num
        elif p[1] == '/' and p[2] in "0123456789" and p[3] == ']':
            num = int(p[2])
            return lambda a: a//num
        elif p[1] in "0123456789" and (p[2], p[3]) == ('-','>') and p[4] in "0123456789":
            f = p[1]
            r = p[4]
            return lambda a: int(str(a).replace(f,r))
        elif (p[1],p[2],p[3]) == ('o','c','t') and p[4] == ']':
            return lambda a: int(oct(a)[2:])
        elif (p[1],p[2],p[3],p[4]) == ('b','k','s','p') and p[5] == ']':
            return lambda a: int(str(a)[:-1]) if a > 9 else 0


        assert False

    def safety(f):
        def safe(a):
            v = f(a)
            if v > 9999:
                return a
            return v
        return safe

    return [
        safety(f(p)) for p in data
    ]


challenge = parse("[*9] [bksp] [1->9] [9] [0->6] [*8] [2] [/3] [oct]")
example = parse("[9] [*9] [/2] [1->9] [oct] [bksp]")

def n_presses(ops, n, starting_values) -> set[int]:
    if n == 0:
        return starting_values

    # print(starting_values)

    resulting_values = { op(sv) for sv in starting_values for op in ops }
    resulting_values = resulting_values.union(starting_values)
    return n_presses(ops, n-1, resulting_values)

def all_presses(ops, starting_values: set[int]) -> set[int]:
    while True:
        s = sum(starting_values)
        print("sv = ", len(starting_values), ", sum = ", s, end = "")

        resulting_values = { op(sv) for sv in starting_values for op in ops }

        starting_values.update(resulting_values)
        ns = sum(starting_values)

        print("\t rv = ", len(starting_values), ", new sum = ", ns)

        if s == ns:
            break

    return starting_values
