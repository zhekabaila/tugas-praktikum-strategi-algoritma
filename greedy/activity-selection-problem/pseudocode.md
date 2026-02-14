Procedure ActivitySelection(activities)

Input:
    activities → daftar pasangan (start, finish)
Output:
    daftar_terpilih → daftar aktivitas yang terpilih

Deklarasi:
    daftar_terpilih ← []

Algoritma:
    1. Urutkan activities berdasarkan waktu selesai (finish_time) secara menaik
    2. Jika activities kosong, return daftar_terpilih
    
    3. Pilih aktivitas pertama:
       last_finish ← finish_time dari activities[0]
       tambahkan activities[0] ke daftar_terpilih
    
    4. Periksa aktivitas berikutnya (dari indeks ke-1):
       for i ← 1 to panjang(activities) - 1 do
           start, finish ← activities[i]
           jika start ≥ last_finish then
               tambahkan (start, finish) ke daftar_terpilih
               last_finish ← finish
           endif
       endfor

    return daftar_terpilih
