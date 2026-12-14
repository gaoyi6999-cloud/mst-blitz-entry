import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m = data[0], data[1]
    vals = data[2:]
    edges = []
    for i in range(m):
        u, v, w = vals[3 * i], vals[3 * i + 1], vals[3 * i + 2]
        if u != v:
            edges.append((w, u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    taken = 0
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == n - 1:  # spanning tree complete: stop early
                break
    print(total if taken == n - 1 or n <= 1 else -1)

if __name__ == "__main__":
    main()
