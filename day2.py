from collections import Counter


def next_col(c, pos):
    order="roygbv"

    pos = pos % 6
    c = order.index(c)

    # print(f"pos={pos}, order={order[pos]}, c={c} (order={order[(c%6)]})")

    # find x
    # pos + x % 7 == c + 7 % 7



    return (c - pos) % 6 if c != pos else 6

def run(prog="obbvb"):
    pos = 0
    for ins in prog:
        travel = next_col(ins, pos)
        pos += travel

        # print(travel)
    return pos

def furthest(pos):
    order="roygbv"
    order = [(next_col(o,pos), o) for o in order]
    order.sort()
    return [b for a,b in order]

def run2(prog="rybryb"):
    left = Counter(prog)
    print(left)
    pos = 0

    while left.total()> 0:
        order = furthest(pos)
        for o in order[-1::-1]:
            if o in left and left[o] > 0:
                left.subtract(o)
                travel = next_col(o, pos)
                print(o, travel)
                print(left)
                pos += travel
                break

    return pos
