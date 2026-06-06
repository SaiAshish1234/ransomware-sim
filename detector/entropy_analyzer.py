import math
import os

def shannon_entropy(filepath):
    """
    Shannon entropy measures randomness in bytes.
    Normal text files: ~3-5 bits/byte
    Encrypted files:   ~7.5-8 bits/byte (near maximum randomness)
    """
    with open(filepath, 'rb') as f:
        data = f.read()
    if not data:
        return 0

    # Count frequency of each byte value (0-255)
    byte_counts = [0] * 256
    for byte in data:
        byte_counts[byte] += 1

    # Calculate entropy
    entropy = 0
    length = len(data)
    for count in byte_counts:
        if count == 0:
            continue
        prob = count / length
        entropy -= prob * math.log2(prob)

    return entropy

ENTROPY_THRESHOLD = 7.2  # above this = likely encrypted

def scan_for_encrypted_files(sandbox_path):
    print(f"[ENTROPY] Scanning {sandbox_path}...")
    for root, dirs, files in os.walk(sandbox_path):
        for file in files:
            filepath = os.path.join(root, file)
            try:
                entropy = shannon_entropy(filepath)
                if entropy > ENTROPY_THRESHOLD:
                    msg = f"[ENTROPY] HIGH ENTROPY ({entropy:.2f} bits) — likely encrypted: {file}"
                    print(msg)
                else:
                    print(f"[ENTROPY] Normal ({entropy:.2f} bits): {file}")
            except Exception as e:
                print(f"[ENTROPY] Could not read {file}: {e}")