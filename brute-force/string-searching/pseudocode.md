Procedure BruteForceStringMatching(T, P)

Input:
    T → teks (String)
    P → pattern (String) yang dicari
Output:
    daftar_indeks → list indeks kemunculan pattern pada teks
    jumlah_perbandingan → total perbandingan karakter yang dilakukan

Deklarasi:
    n ← panjang T
    m ← panjang P
    jumlah_perbandingan ← 0
    daftar_indeks ← []

Algoritma:
    for i ← 0 to n - m do
        cocok ← true
        
        for j ← 0 to m - 1 do
            jumlah_perbandingan ← jumlah_perbandingan + 1
            
            if T[i + j] ≠ P[j] then
                cocok ← false
                break
            endif
        endfor
        
        if cocok = true then
            tambahkan i ke daftar_indeks
        endif
    endfor
    
    return daftar_indeks, jumlah_perbandingan
