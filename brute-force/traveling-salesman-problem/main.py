import time
from itertools import permutations

def tsp_bruteforce(matrix):
    n = len(matrix)
    kota = list(range(1, n))
    min_jarak = float('inf')
    rute_terbaik = None
    jumlah_rute = 0

    for p in permutations(kota):
        jarak = 0
        current = 0  # kota A
        
        for k in p:
            jarak += matrix[current][k]
            current = k
        
        jarak += matrix[current][0]  # kembali ke A
        
        jumlah_rute += 1
        
        if jarak < min_jarak:
            min_jarak = jarak
            rute_terbaik = p

    return rute_terbaik, min_jarak, jumlah_rute

# INPUT
matrix = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

# PROSES
start = time.time()
rute, jarak_min, total_rute = tsp_bruteforce(matrix)
end = time.time()

runtime = end - start

# OUTPUT 
print("Jumlah kota:", len(matrix))
print("Permutasi rute (n-1)!:", total_rute)
print("Jumlah rute diperiksa:", total_rute)
print("Rute terpendek (selain A):", rute)
print("Total jarak minimum:", jarak_min)
print("Runtime:", runtime, "detik")
