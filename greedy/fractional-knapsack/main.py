def fractional_knapsack(items, capacity):
    # Hitung rasio dan urutkan
    items.sort(key=lambda x: x[1]/x[0], reverse=True)
    
    total_value = 0.0
    
    for weight, value in items:
        if capacity >= weight:
            capacity -= weight
            total_value += value
        else:
            fraction = capacity / weight
            total_value += value * fraction
            break
    
    return total_value


# Data
items = [(10,60), (20,100), (30,120)]
capacity = 50

hasil = fractional_knapsack(items, capacity)

print("Barang tersedia :", items)
print("Kapasitas tas   :", capacity)
print("Total nilai maksimum :", hasil)
