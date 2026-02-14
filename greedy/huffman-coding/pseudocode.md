Procedure BuildHuffmanTree(symbols, frequencies)

Input:
    symbols → daftar simbol
    frequencies → frekuensi masing-masing simbol
Output:
    root → akar (root node) dari pohon Huffman

Algoritma:
    1. Buat min-heap berisi node untuk setiap simbol (freq, symbol)
    2. Selama jumlah node di heap > 1 do:
           left ← hapus dan ambil node dengan frekuensi terkecil dari heap
           right ← hapus dan ambil node dengan frekuensi terkecil berikutnya
           merged ← buat node baru dengan freq = left.freq + right.freq
           atur left sebagai anak kiri dan right sebagai anak kanan dari merged
           masukkan merged kembali ke heap
       endwhile
    3. return node terakhir yang tersisa di heap (root)

Procedure GenerateCodes(node, current_code, codes_dict)
    1. Jika node adalah leaf (memiliki simbol) then:
           tambahkan {node.symbol: current_code} ke codes_dict
    2. Jika node memiliki anak kiri then:
           GenerateCodes(node.left, current_code + "0", codes_dict)
    3. Jika node memiliki anak kanan then:
           GenerateCodes(node.right, current_code + "1", codes_dict)
    4. return codes_dict
