Procedure CoinChange(coins, target)

Input:
    coins → daftar nilai koin yang tersedia
    target → nilai uang yang ingin dicapai
Output:
    daftar_koin → list koin yang dipilih
    jumlah_koin → total jumlah koin yang dipilih

Deklarasi:
    daftar_koin ← []
    jumlah_koin ← 0

Algoritma:
    1. Urutkan coins secara menurun (dari koin terbesar)
    
    2. Untuk setiap coin dalam coins do:
           selama target ≥ coin do:
                target ← target - coin
                tambahkan coin ke daftar_koin
                jumlah_koin ← jumlah_koin + 1
           endwhile
       endfor

    return daftar_koin, jumlah_koin
