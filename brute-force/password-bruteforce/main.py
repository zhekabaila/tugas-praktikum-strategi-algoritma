import time
from itertools import product

def password_bruteforce(alfabet, target, L):
    total_kombinasi = len(alfabet) ** L
    percobaan = 0

    for kombinasi in product(alfabet, repeat=L):
        percobaan += 1
        kandidat = "".join(kombinasi)

        if kandidat == target:
            return percobaan, total_kombinasi

    return percobaan, total_kombinasi

# INPUT
alfabet = ['a', 'b', 'c', '1', '2']
target = "b1a"
L = 3

# PROSES
start = time.time()
percobaan_ke, total = password_bruteforce(alfabet, target, L)
end = time.time()

runtime = end - start

# OUTPUT
print("Alfabet:", alfabet)
print("Panjang password:", L)
print("Total kombinasi (|Σ|^L):", total)
print("Password ditemukan pada percobaan ke:", percobaan_ke)
print("Total kombinasi diperiksa:", percobaan_ke)
print("Runtime:", runtime, "detik")
