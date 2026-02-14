import time

def subset_sum_bruteforce(A, target):
    n = len(A)
    total_subset = 2 ** n
    daftar_hasil = []
    total_subset_diperiksa = 0

    for i in range(total_subset):
        subset = []
        jumlah = 0

        for j in range(n):
            if (i >> j) & 1 == 1:
                subset.append(A[j])
                jumlah += A[j]

        total_subset_diperiksa += 1

        if jumlah == target:
            daftar_hasil.append(subset)

    return daftar_hasil, total_subset_diperiksa

# INPUT
A = [3, 5, 9, 12]
target = 17

# PROSES
start = time.time()
hasil, total = subset_sum_bruteforce(A, target)
end = time.time()

runtime = end - start
# OUTPUT
print("Array A:", A)
print("Target:", target)
print("Jumlah elemen (n):", len(A))
print("Total subset (2^n):", 2**len(A))
print("Total subset diperiksa:", total)
print("Subset yang memenuhi target:")

for i, subset in enumerate(hasil, 1):
    print(str(i) + ".", subset)

print("Runtime:", runtime, "detik")
