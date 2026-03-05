Procedure Merge(arr, left, mid, right)

Input:
    arr   → array yang sedang diurutkan
    left  → indeks awal subarray
    mid   → indeks tengah subarray
    right → indeks akhir subarray
Output:
    arr → subarray arr[left..right] yang sudah tergabung secara terurut

Algoritma:
    leftArr  ← arr[left .. mid]
    rightArr ← arr[mid+1 .. right]

    selama i < panjang(leftArr) DAN j < panjang(rightArr) do
        jika leftArr[i] ≤ rightArr[j] then
            arr[k] ← leftArr[i]
            i ← i + 1
        else
            arr[k] ← rightArr[j]
            j ← j + 1
        endif
        k ← k + 1
    endwhile

    selama i < panjang(leftArr) do
        arr[k] ← leftArr[i]
        i ← i + 1
        k ← k + 1
    endwhile

    selama j < panjang(rightArr) do
        arr[k] ← rightArr[j]
        j ← j + 1
        k ← k + 1
    endwhile

-------------------------------------------------------

Procedure MergeSort(arr, left, right)

Input:
    arr   → array bilangan
    left  → indeks awal
    right → indeks akhir
Output:
    arr → array arr[left..right] yang sudah terurut

Algoritma:
    jika left ≥ right then
        return
    endif

    mid ← Math.floor((left + right) / 2)

    MergeSort(arr, left, mid)
    MergeSort(arr, mid + 1, right)

    Merge(arr, left, mid, right)