Procedure BinarySearch(arr, left, right, target)

Input:
    arr    → array bilangan yang sudah terurut
    left   → indeks awal range pencarian
    right  → indeks akhir range pencarian
    target → nilai yang dicari
Output:
    index → indeks posisi target dalam array, atau -1 jika tidak ditemukan

Algoritma:
    jika left > right then
        return -1
    endif

    mid ← Math.floor((left + right) / 2)

    jika arr[mid] = target then
        return mid
    else if target < arr[mid] then
        return BinarySearch(arr, left, mid - 1, target)
    else
        return BinarySearch(arr, mid + 1, right, target)
    endif