# rsa_logic.py

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    else:
        g, x1, y1 = egcd(b, a % b)
        return (g, y1, x1 - (a // b) * y1)

def modinv(e, phi):
    g, x, y = egcd(e, phi)
    if g != 1:
        return None
    else:
        return x % phi

def find_e(phi):
    common = 65537
    from math import gcd as mgcd
    if mgcd(common, phi) == 1:
        return common
    e = 3
    while e < phi:
        if mgcd(e, phi) == 1:
            return e
        e += 2
    raise ValueError("نشد e پیدا شود")

def text_to_blocks(text, n):
    data = text.encode('utf-8')
    n_bits = n.bit_length()
    max_bytes = max((n_bits - 1) // 8, 1)
    blocks = []
    for i in range(0, len(data), max_bytes):
        chunk = data[i:i+max_bytes]
        blocks.append(int.from_bytes(chunk, byteorder='big'))
    return blocks

def blocks_to_text(blocks):
    parts = []
    for b in blocks:
        length = (b.bit_length() + 7) // 8
        parts.append(b.to_bytes(length, byteorder='big') if length>0 else b'')
    return b''.join(parts).decode('utf-8', errors='replace')

def encrypt_blocks(blocks, e, n):
    return [pow(b, e, n) for b in blocks]

def decrypt_blocks(blocks, d, n):
    return [pow(c, d, n) for c in blocks]

def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = find_e(phi)
    d = modinv(e, phi)
    return {"e": e, "n": n, "d": d}

def encrypt_text(text, e, n):
    blocks = text_to_blocks(text, n)
    for b in blocks:
        if b >= n:
            raise ValueError("یکی از بلاک‌ها بزرگتر از n شد")
    cipher = encrypt_blocks(blocks, e, n)
    return cipher

def decrypt_text(cipher_blocks, d, n):
    plain_blocks = decrypt_blocks(cipher_blocks, d, n)
    return blocks_to_text(plain_blocks)
