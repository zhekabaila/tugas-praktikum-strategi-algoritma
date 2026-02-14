import time

def brute_force_string_matching(T, P):
    n = len(T)
    m = len(P)
    jumlah_perbandingan = 0
    daftar_indeks = []

    for i in range(n - m + 1):
        cocok = True
        
        for j in range(m):
            jumlah_perbandingan += 1
            
            if T[i + j] != P[j]:
                cocok = False
                break
        
        if cocok:
            daftar_indeks.append(i)

    return daftar_indeks, jumlah_perbandingan

# INPUT
T = "ALGORITMASTRATEGIALGORITMA"
P = "RIT"

# PROSES
start = time.time()
hasil, perbandingan = brute_force_string_matching(T, P)
end = time.time()

runtime = end - start

# OUTPUT 
print("Teks:", T)
print("Pattern:", P)
print("Panjang teks (n):", len(T))
print("Panjang pattern (m):", len(P))
print("Jumlah kemungkinan posisi:", len(T) - len(P) + 1)
print("Indeks kemunculan pattern:", hasil)
print("Jumlah perbandingan karakter:", perbandingan)
print("Runtime:", runtime, "detik")
