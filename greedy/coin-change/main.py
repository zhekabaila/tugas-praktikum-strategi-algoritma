def coin_change(coins, target):
    coins.sort(reverse=True)
    daftar_koin = []
    jumlah_koin = 0

    for coin in coins:
        while target >= coin:
            target -= coin
            daftar_koin.append(coin)
            jumlah_koin += 1

    return daftar_koin, jumlah_koin


# Data
coins = [1, 5, 10, 25]
target = 68

hasil, total = coin_change(coins, target)

print("Koin tersedia :", coins)
print("Target        :", target)
print("Koin terpilih :", hasil)
print("Total koin    :", total)
