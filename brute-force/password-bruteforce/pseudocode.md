Procedure PasswordBruteForce(alfabet, target, L)

Input:
    alfabet → daftar karakter yang tersedia
    target → password yang dicari
    L → panjang password
Output:
    percobaan → jumlah percobaan yang dilakukan
    total_kombinasi → total seluruh kombinasi (len(alfabet)^L)

Deklarasi:
    total_kombinasi ← panjang(alfabet) ^ L
    percobaan ← 0

Algoritma:
    for setiap kombinasi k in product(alfabet, repeat=L) do
        percobaan ← percobaan + 1
        kandidat ← gabungkan karakter dalam k menjadi string
        
        if kandidat = target then
            return percobaan, total_kombinasi
        endif
    endfor

    return percobaan, total_kombinasi
