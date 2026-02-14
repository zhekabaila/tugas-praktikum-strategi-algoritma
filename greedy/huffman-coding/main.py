import heapq

class Node:
    def __init__(self, freq, symbol=None, left=None, right=None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman(symbols, frequencies):
    heap = []
    for i in range(len(symbols)):
        heapq.heappush(heap, Node(frequencies[i], symbols[i]))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(left.freq + right.freq, None, left, right)
        heapq.heappush(heap, merged)

    return heap[0]


def generate_codes(node, current="", codes=None):
    if codes is None:
        codes = {}

    if node.symbol is not None:
        codes[node.symbol] = current

    if node.left:
        generate_codes(node.left, current + "0", codes)

    if node.right:
        generate_codes(node.right, current + "1", codes)

    return codes


symbols = ['A','B','C','D','E','F']
frequencies = [5,9,12,13,16,45]

root = build_huffman(symbols, frequencies)
codes = generate_codes(root)

print("Huffman Codes:")
print("Symbol | Freq | Code | Length")
print("--------------------------------")

total_bits = 0
for s in sorted(codes):
    length = len(codes[s])
    freq = frequencies[symbols.index(s)]
    total_bits += freq * length
    print(f"  {s}   |  {freq}  | {codes[s]} |   {length}")

fixed_bits = 3
original_bits = 100 * fixed_bits
compression_ratio = total_bits / original_bits
space_saving = (1 - compression_ratio) * 100

print("\nFixed-length bits per symbol:", fixed_bits)
print("Total bits (original):", original_bits)
print("Total bits (compressed):", total_bits)
print("Compression ratio:", round(compression_ratio,4))
print("Space saving:", round(space_saving,2), "%")
