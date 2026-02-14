def activity_selection(activities):
    # Urutkan berdasarkan waktu selesai
    activities.sort(key=lambda x: x[1])
    
    daftar_terpilih = []
    
    # Pilih aktivitas pertama
    last_finish = activities[0][1]
    daftar_terpilih.append(activities[0])
    
    # Periksa aktivitas berikutnya
    for i in range(1, len(activities)):
        start, finish = activities[i]
        if start >= last_finish:
            daftar_terpilih.append((start, finish))
            last_finish = finish
    
    return daftar_terpilih


# Data
activities = [(1,4), (3,5), (0,6), (5,7), (8,9)]

hasil = activity_selection(activities)

print("Aktivitas tersedia :", activities)
print("Aktivitas terpilih :", hasil)
print("Jumlah aktivitas   :", len(hasil))
