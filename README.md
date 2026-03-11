# Huffmann 
A comprehensive implementation of Huffman Coding, a lossless data compression algorithm that generates optimal prefix-free binary codes based on character frequencies. This algorithm is widely used in JPEG, MP3, and ZIP compression formats.

##  Problem Description

Given a set of characters and their frequencies, generate **optimal prefix-free binary codes** to minimize the total number of bits needed for encoding. Huffman coding ensures that more frequent characters get shorter codes, resulting in optimal compression.


### Example: "hello world"

| Character | Frequency | Huffman Code |
|-----------|-----------|--------------|
| ' '       | 1         | 100          |
| 'd'       | 1         | 111          |
| 'e'       | 1         | 1101         |
| 'h'       | 1         | 1100         |
| 'l'       | 3         | 00           |
| 'o'       | 2         | 01           |
| 'r'       | 1         | 1011         |
| 'w'       | 1         | 1010         |

**Original bits:** 11 chars × 8 bits = 88 bits  
**Compressed bits:** 35 bits  
**Compression ratio:** 39.8%

##  Algorithm Analysis

### Time Complexity
- **Building heap:** O(n)
- **Building tree:** O(n log n)
- **Generating codes:** O(n)
- **Overall: O(n log n)**

### Space Complexity
- **Auxiliary Space:** O(n) for the tree and codes storage

### Key Properties
- **Prefix-Free** - No code is a prefix of another, enabling unambiguous decoding
- **Optimal** - Minimizes weighted path length (proven optimal)
- **Lossless** - Perfect reconstruction of original data
- **Greedy Choice** - Always merge two nodes with smallest frequencies

## Complete Python Implementation

### HuffmanNode Class
```python
import heapq
from collections import Counter

class HuffmanNode:
    """
    Node class for Huffman tree
    
    Each node stores a character, its frequency, and references to left/right children.
    The __lt__ method allows nodes to be compared by frequency in the heap.
    """
    
    def __init__(self, char, freq):
        """
        Initialize a Huffman tree node
        
        Args:
            char: Character stored in node (None for internal nodes)
            freq: Frequency of character (or sum for internal nodes)
        """
        self.char = char          # Character (None for internal nodes)
        self.freq = freq          # Frequency count
        self.left = None          # Left child (initialized as None)
        self.right = None         # Right child (initialized as None)
    
    def __lt__(self, other):
        """
        Less than comparison for heap queue
        Allows nodes to be compared by frequency
        """
        return self.freq < other.freq
    
    def __str__(self):
        """String representation for debugging"""
        if self.char:
            return f"'{self.char}'({self.freq})"
        return f"internal({self.freq})"
