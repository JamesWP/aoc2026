from collections import defaultdict


example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

challenge = open("day7.txt").read().strip()


def dig(d):
    if d[0] == "-":
        return -int(d[1:])
    if d[0] == "+":
        return int(d[1:])
    return int(d)


def coord(coord):
    x, y = coord.split(",")
    return dig(x), dig(y)


def offset(c, o):
    return c[0] + o[0], c[1] + o[1]

def offset_of(a,b):
    return b[0]-a[0], b[1]-a[1]

def neg(c):
    return -c[0], -c[1]

def between(a, b):
    return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2

class Rec:
    def __init__(self, d, p, c):
        self.deps = d
        self.places = p
        self.calc = c

    def ready(self, locs):
        return all(d in locs for d in self.deps)


def parse(line):
    if "at" in line:
        a, b = line.split(" is at ")
        yield Rec((), a, lambda l: coord(b))
    elif "from" in line:
        f, b = line.split(" from ")
        a, o = f.split(" is ")
        yield Rec(d=(b,), p=a, c=lambda l: offset(l[b], coord(o)))
        yield Rec(d=(a,), p=b, c=lambda l: offset(l[a], neg(coord(o))))
    elif "between" in line:
        a, o = line.split(" is between ")
        b, c = o.split(" and ")

        # B  A  C
        yield Rec(d=(b, c), p=a, c=lambda l: between(l[b], l[c]))
        yield Rec(d=(a, b), p=c, c=lambda l: offset(l[a],offset_of(l[b], l[a])))
        yield Rec(d=(c, a), p=b, c=lambda l: offset(l[a],offset_of(l[c], l[a])))
    else:
        assert line

def shovel(data=example, item="SHOVEL"):
    records = [r for line in data.split("\n") for r in parse(line)]
    records_by_deps = defaultdict(list)

    for r in records:
        for d in r.deps:
            records_by_deps[d].append(r)

    locs = {}

    while item not in locs:
        leaves = [r for r in records if r.ready(locs) and r.places not in locs]

        assert leaves

        print(len(locs), len(records), sep="/")
        for r in leaves:
            locs[r.places] = r.calc(locs)

    return locs[item]

"""
X is between PSDP and TKQPJF
WBJ is +166,-60 from PSDP
TKQPJF is -166,+60 from FTDTQ
    """