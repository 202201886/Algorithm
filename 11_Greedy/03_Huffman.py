import heapq
from collections import Counter

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Compare node frequencies
    def __lt__(self, other):
        return self.freq < other.freq


def buildHuffmanTree(text):
    frequency = Counter(text)

    heap = []

    for char, freq in frequency.items():
        heapq.heappush(heap, Node(char, freq))

    # Build the Huffman tree
    while len(heap) > 1:
        # Select two minimum-frequency nodes
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        # Create a parent node
        parent = Node(None, left.freq + right.freq)
        parent.left = left
        parent.right = right

        # Insert the parent node
        heapq.heappush(heap, parent)

    return heap[0] if heap else None

def generateCodes(node, code, codes):
    if node is None:
        return

    # Leaf node
    if node.char is not None:
        codes[node.char] = code or "0"
        return

    # Traverse left and right branches
    generateCodes(node.left, code + "0", codes)
    generateCodes(node.right, code + "1", codes)


def HuffmanCoding(text):
    # Build the Huffman tree
    root = buildHuffmanTree(text)

    # Generate Huffman codes
    codes = {}
    generateCodes(root, "", codes)

    # Encode the text
    encoded = ''.join(codes[char] for char in text)

    return codes, encoded

text = "aaabaacdd"

codes, encoded = HuffmanCoding(text)

print("Original text:", text)

print("\nHuffman Codes:")
for char in sorted(codes):
    print(f"{char}: {codes[char]}")

print("\nEncoded text:", encoded)