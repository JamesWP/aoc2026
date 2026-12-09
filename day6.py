from collections import defaultdict
from math import floor, sqrt

example="""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

challenge = open('day6.txt').read().strip()

def center(data=example):
    connections = data.split("\n")

    cons = []

    for connection in connections:
        a,r = connection.split("-")
        for b in r.split(","):
          cons.append((a,b))
          cons.append((b,a))

    # print(cons)

    edges_from = defaultdict(set)

    for (a,b) in cons:
        edges_from[a].add(b)

    nodes = set(edges_from.keys())

    size = floor(sqrt(len(nodes)))
    print("size", size)

    starting_set = {n for n in nodes if len(edges_from.get(n, set())) == 2}

    # print(starting_set)

    assert len(starting_set) == 4

    visited = set(starting_set)
    last_connected = set()

    while len(visited) != len(nodes):
        connected = [
            n for n in nodes
            if n not in visited
            and any(
                True for edge in edges_from[n]
                if edge in visited
            )
        ]
        last_connected = connected

        assert len(connected) > 0

        visited.update(connected)


        # print(connected)

    print(last_connected)

    # center, = last_connected

    dist, _ = dijkstra(nodes, edges_from, 1)
    print(dist[2], dist[3])


def dijkstra(nodes, edges, source):
    queue = set(nodes)
    dist = {}
    prev = {}

    dist[source] = 0

    while len(queue) > 0:
        u = None

        for e in queue:
            if u not in dist:
                u = e
            if u in dist and e in dist and dist[u] > dist[e]:
                u = e

        queue.remove(u)

        u_edges = edges[u]
        u_dist = dist[u]

        for v in u_edges:
            alt = u_dist + 1
            if v not in dist or dist[v] > alt:
                dist[v] = alt
                prev[v] = u

    return dist, prev
