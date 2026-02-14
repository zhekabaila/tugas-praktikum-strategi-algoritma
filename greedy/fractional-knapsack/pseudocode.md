Procedure FractionalKnapsack(items, capacity)

Input:
    items → daftar pasangan (weight, value)
    capacity → kapasitas maksimum tas
Output:
    total_value → total nilai maksimum yang bisa dibawa

Deklarasi:
    total_value ← 0.0

Algoritma:
    1. Urutkan items berdasarkan rasio (value/weight) secara menurun
    
    2. Untuk setiap (weight, value) dalam items do:
           jika capacity ≥ weight then:
               capacity ← capacity - weight
               total_value ← total_value + value
           else:
               fraction ← capacity / weight
               total_value ← total_value + (value * fraction)
               break (keluar dari loop)
           endif
       endfor

    return total_value
