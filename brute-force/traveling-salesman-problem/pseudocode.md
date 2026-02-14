Procedure TSP_BruteForce(matrix)

Input:
    matrix → matriks jarak antar kota n x n
Output:
    rute_terbaik → permutasi kota yang menghasilkan jarak minimum
    min_jarak → total jarak minimum yang ditemukan
    jumlah_rute → total permutasi rute yang diperiksa

Deklarasi:
    n ← jumlah baris pada matrix
    kota ← list(1, 2, ..., n-1)
    min_jarak ← ∞ (tak hingga)
    rute_terbaik ← null
    jumlah_rute ← 0

Algoritma:
    Generate semua permutasi dari kota
    
    for setiap permutasi p do
        jarak ← 0
        current ← 0   // Dimulai dari kota 0
        
        for setiap kota k dalam p do
            jarak ← jarak + matrix[current][k]
            current ← k
        endfor
        
        jarak ← jarak + matrix[current][0] // Kembali ke kota 0
        
        jumlah_rute ← jumlah_rute + 1
        
        if jarak < min_jarak then
            min_jarak ← jarak
            rute_terbaik ← p
        endif
    endfor
    
    return rute_terbaik, min_jarak, jumlah_rute
