Procedure MaxCrossingSubarray(arr, left, mid, right)

Input:
    arr   → array bilangan
    left  → indeks awal
    mid   → indeks tengah
    right → indeks akhir
Output:
    leftSum + rightSum → jumlah subarray maksimum yang melewati mid

Algoritma:
    leftSum ← -∞
    sum ← 0
    for i ← mid down to left do
        sum ← sum + arr[i]
        jika sum > leftSum then
            leftSum ← sum
        endif
    endfor

    rightSum ← -∞
    sum ← 0
    for j ← mid + 1 to right do
        sum ← sum + arr[j]
        jika sum > rightSum then
            rightSum ← sum
        endif
    endfor

    return leftSum + rightSum

-------------------------------------------------------

Procedure MaxSubarray(arr, left, right)

Input:
    arr   → array bilangan
    left  → indeks awal
    right → indeks akhir
Output:
    nilai maksimum subarray dalam arr[left..right]

Algoritma:
    jika left = right then
        return arr[left]
    endif

    mid ← Math.floor((left + right) / 2)

    leftMax  ← MaxSubarray(arr, left, mid)
    rightMax ← MaxSubarray(arr, mid + 1, right)
    crossMax ← MaxCrossingSubarray(arr, left, mid, right)

    return Math.max(leftMax, rightMax, crossMax)