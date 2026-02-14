Procedure JobScheduling(jobs)

Input:
    jobs → daftar tuple (job_id, deadline, profit)
Output:
    slot → array berisi urutan pekerjaan terpillih
    total_profit → total profit maksimum

Deklarasi:
    total_profit ← 0

Algoritma:
    1. Urutkan jobs berdasarkan profit secara menurun
    
    2. Cari deadline tertinggi (max_deadline) dari semua pekerjaan
    
    3. Buat array slot berukuran max_deadline, isi dengan null (kosong)
    
    4. Untuk setiap (job_id, deadline, profit) dalam jobs do:
           // Coba tempatkan pekerjaan mulai dari slot deadline-1 mundur ke 0
           for i ← (deadline - 1) down to 0 do:
                jika slot[i] adalah null then:
                    slot[i] ← job_id
                    total_profit ← total_profit + profit
                    break (lanjut ke pekerjaan berikutnya)
                endif
           endfor
       endfor

    return slot, total_profit
