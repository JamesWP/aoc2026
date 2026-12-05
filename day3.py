class Grid:
    def __init__ (self, grid="##\n##"):
        grid = tuple(tuple(c == "#" for c in row) for row in grid.split("\n") )
        self.cells = grid
        self.width = len(self.cells[0])
        self.height = len(self.cells)

    def square(self,x,y,size,rot):
        tl = x+rot, y
        tr = size+1+x, y+rot
        bl = x, size+1+y-rot
        br = size+1+x-rot, size+1+y

        return all(self.at(x) for x in (tl, tr, bl, br))

    def at(self, p):
        x,y = p
        return self.cells[y][x]


def count(grid="##\n##", rot=False):
    g = Grid(grid)

    # print("begin")
    count = 0
    for size in range(g.width-1):
        for r in range(size+1) if rot else (0,):
            for x in range(g.width - (size+1)):
                for y in range(g.height - (size+1)):
                    # print(x,y, size, r)
                    if g.square(x,y,size,r):
                        # print("yep")
                        count += 1

    return count

assert 1 == count("""#...#
.....
.....
.....
#...#""")

assert 1 == count(""".#..#
.....
.....
.#..#
.....""")

assert 1 == count(""".....
.....
.##..
.##..
.....""")

assert 1 == count("""#.###
.##.#
##.##
.#.#.
.##.#""")

assert 2 == count("""#..#
.##.
.##.
#..#""")

assert 2 == count("""#...#
.....
..#.#
.....
#.#.#""")

assert 2 == count("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""")

assert 2 == count(""".##..
.##.#
.....
#.##.
..##.""")

assert 5 == count("""#.#.#
.....
#.#.#
.....
#.#.#""")

assert 30 == count("""#####
#####
#####
#####
#####""")

# rotation
assert 1 == count("""#...#
.....
.....
.....
#...#""", rot=True)

assert 1 == count(""".#...
....#
.....
#....
...#.""", rot=True)

assert 1 == count("""..#..
.....
#...#
.....
..#..""", rot=True)

assert 1 == count("""....#..
.......
#......
.......
......#
.......
..#....""", rot=True)

assert 6 ==count("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", rot=True)

assert 6 ==count("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", rot=True)
