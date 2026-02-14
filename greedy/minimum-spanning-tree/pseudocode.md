Procedure Kruskal(vertices, edges)

Input:
    vertices → daftar simpul (nodes)
    edges → daftar sisi (u, v, weight)
Output:
    mst → daftar sisi yang membentuk Minimum Spanning Tree
    total_weight → total bobot seluruh sisi dalam MST

Deklarasi:
    mst ← []
    total_weight ← 0
    parent ← map/dictionary untuk menyimpan representasi set (Disjoint Set)
    rank ← map/dictionary untuk optimasi Union by Rank

Algoritma:
    1. Urutkan edges berdasarkan weight secara menaik
    
    2. Inisialisasi setiap vertex v dalam vertices:
           parent[v] ← v
           rank[v] ← 0

    3. Untuk setiap (u, v, weight) dalam edges do:
           root_u ← Find(parent, u)
           root_v ← Find(parent, v)
           
           // Jika u dan v berada di set berbeda (tidak membentuk siklus)
           jika root_u ≠ root_v then:
               tambahkan (u, v, weight) ke mst
               Union(parent, rank, root_u, root_v)
               total_weight ← total_weight + weight
           endif
       endfor

    return mst, total_weight
