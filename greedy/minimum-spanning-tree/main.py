def find(parent, i):
    if parent[i] == i:
        return i
    return find(parent, parent[i])


def union(parent, rank, x, y):
    root_x = find(parent, x)
    root_y = find(parent, y)

    if rank[root_x] < rank[root_y]:
        parent[root_x] = root_y
    elif rank[root_x] > rank[root_y]:
        parent[root_y] = root_x
    else:
        parent[root_y] = root_x
        rank[root_x] += 1


def kruskal(vertices, edges):
    edges.sort(key=lambda x: x[2])
    
    parent = {}
    rank = {}
    
    for v in vertices:
        parent[v] = v
        rank[v] = 0

    mst = []
    total_weight = 0

    for u, v, weight in edges:
        if find(parent, u) != find(parent, v):
            mst.append((u, v, weight))
            union(parent, rank, u, v)
            total_weight += weight

    return mst, total_weight


# Data
vertices = ['A','B','C','D']
edges = [
    ('A','B',1),
    ('A','C',3),
    ('B','C',2),
    ('B','D',4),
    ('C','D',5)
]

mst, total = kruskal(vertices, edges)

print("Sisi dalam MST :", mst)
print("Total bobot    :", total)
