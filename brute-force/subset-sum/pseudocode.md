Procedure SubsetSumBruteForce(A, target)

Input:
    A → himpunan bilangan (array)
    target → nilai jumlah yang dicari
Output:
    daftar_hasil → list subset yang jumlahnya sama dengan target
    total_subset_diperiksa → total subset yang telah diperiksa

Deklarasi:
    n ← panjang A
    total_subset ← 2^n
    daftar_hasil ← []
    total_subset_diperiksa ← 0

Algoritma:
    for i ← 0 to total_subset - 1 do
        subset ← []
        jumlah ← 0
        
        for j ← 0 to n - 1 do
            if (i >> j) & 1 = 1 then
                tambahkan A[j] ke subset
                jumlah ← jumlah + A[j]
            endif
        endfor
        
        total_subset_diperiksa ← total_subset_diperiksa + 1
        
        if jumlah = target then
            tambahkan subset ke daftar_hasil
        endif
    endfor
    
    return daftar_hasil, total_subset_diperiksa
