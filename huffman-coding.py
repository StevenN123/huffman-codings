def huffman_coding(text):
    """
    Compress text using Huffman coding
    
    Args:
        text: Input string to compress
    
    Returns:
        tuple (row): (encoded_text, codes_dict, tree_root)
    """
    # Step 1: Count frequency of each character
    frequency = Counter(text)
    print(f"Character frequencies: {dict(frequency)}")
    
    # Step 2: Create a priority queue (min-heap) of leaf nodes
    heap = []
    for char, freq in frequency.items():
        node = HuffmanNode(char, freq)
        heapq.heappush(heap, node)
    
    print(f"Initial heap size: {len(heap)} nodes")
    
    # Step 3: Build Huffman tree by merging nodes
    merge_step = 1
    while len(heap) > 1:
        # Pop two nodes with smallest frequencies
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        
        print(f"Step {merge_step}: Merging {left} + {right}")
        
        # Create internal node with combined frequency
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        
        # Push merged node back to heap
        heapq.heappush(heap, merged)
        merge_step += 1
    
    # Step 4: Generate Huffman codes by cross or tranverse the tree
    codes = {}
    
    def generate_codes(node, code=""):
        """
        Recursively traverse Huffman tree to generate codes
        
        Args:
            node: Current node in traversal
            code: Current code string built so far
        """
        if node is None:
            return
        
        if node.char is not None:  # Leaf node found
            codes[node.char] = code
            display_char = "' '" if node.char == ' ' else f"'{node.char}'"
            print(f"  Code for {display_char}: {code}")
            return
        
        # Repeatedly traverse left (add '0') and right (add '1')
        generate_codes(node.left, code + "0")
        generate_codes(node.right, code + "1")
    
    # Get root of Huffman tree
    root = heap[0] if heap else None
    
    # Generate codes starting from root
    print("\nGenerating Huffman codes:")
    if root:
        generate_codes(root)
    
    # Step 5: Encode the original text
    encoded = ""
    for char in text:
        encoded += codes[char]
    
    return encoded, codes, root
