import gc
import os

gc.disable()


def solve(data):
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    # Hybrid by density: Prim's heap only pays off on tiny dense
    # graphs; everywhere else Kruskal over packed integer edges
    # wins because the sort runs in C. Benchmarked locally:
    # packed Kruskal beat heap Prim on both the practice graph
    # (17,600 vertices) and a complete 390-vertex graph.
    if n < 200 and m > 16 * n:
        from _heapq import heapify, heappop, heappush

        adj = [[] for _ in range(n)]
        for u, v, w in zip(it, it, it):
            if u != v:
                adj[u].append((w, v))
                adj[v].append((w, u))
        seen = bytearray(n)
        seen[0] = 1
        heap = adj[0][:]
        heapify(heap)
        total = 0
        taken = 0
        need = n - 1
        while heap and taken < need:
            w, v = heappop(heap)
            if seen[v]:
                continue
            seen[v] = 1
            total += w
            taken += 1
            for e in adj[v]:
                if not seen[e[1]]:
                    heappush(heap, e)
        return total if taken == need else -1

    # Pack each edge into one int: weight in the high bits
    # (w < 2**62), then u and v in 16 bits each (n <= 50,000).
    # Sorting plain ints is far faster than sorting tuples, and
    # exact integer weights survive untouched (no float anywhere).
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
    with open(out, "w") as f:
        f.write(str(ans))
        f.write("\n")
    # Skip interpreter teardown; the answer is already flushed.
    os._exit(0)


if __name__ == "__main__":
    main()
