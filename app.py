from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# ---------------- RSA Logic ----------------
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
    return x % phi

def find_e(phi):
    common = 65537
    if gcd(common, phi) == 1:
        return common
    e = 3
    while e < phi:
        if gcd(e, phi) == 1:
            return e
        e += 2
    raise ValueError("Cannot find e")

def bytes_to_int(b: bytes) -> int:
    return int.from_bytes(b, 'big')

def int_to_bytes(i: int) -> bytes:
    length = (i.bit_length() + 7) // 8
    return i.to_bytes(length, 'big') if length > 0 else b''

def text_to_blocks(text: str, n: int):
    data = text.encode('utf-8')
    n_bits = n.bit_length()
    max_bytes = max((n_bits - 1) // 8, 1)
    blocks = []
    for i in range(0, len(data), max_bytes):
        chunk = data[i:i+max_bytes]
        blocks.append(bytes_to_int(chunk))
    return blocks

def blocks_to_text(blocks):
    return b''.join(int_to_bytes(b) for b in blocks).decode('utf-8', errors='replace')

def encrypt_blocks(blocks, e, n):
    return [pow(b, e, n) for b in blocks]

def decrypt_blocks(blocks, d, n):
    return [pow(c, d, n) for c in blocks]

# ---------------- Flask App ----------------
app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/generate_keys", methods=["POST"])
def generate_keys():
    data = request.get_json()
    try:
        p = int(data["p"])
        q = int(data["q"])
        if p <= 1 or q <= 1 or p == q:
            return jsonify({"error": "p و q باید عدد صحیح بزرگ‌تر از 1 و متفاوت باشند."}), 400
        n = p * q
        phi = (p - 1) * (q - 1)
        e = find_e(phi)
        d = modinv(e, phi)
        if d is None:
            return jsonify({"error": "قادر به محاسبهٔ d نشدیم."}), 400
        return jsonify({"e": e, "n": n, "d": d})
    except Exception as ex:
        return jsonify({"error": str(ex)}), 400

@app.route("/encrypt", methods=["POST"])
def encrypt():
    data = request.get_json()
    try:
        e = int(data["e"])
        n = int(data["n"])
        text = data["text"]
        blocks = text_to_blocks(text, n)
        for b in blocks:
            if b >= n:
                return jsonify({"error": "یکی از بلاک‌ها از n بزرگ‌تر شد."}), 400
        cipher_blocks = encrypt_blocks(blocks, e, n)
        return jsonify({"cipher": cipher_blocks})
    except Exception as ex:
        return jsonify({"error": str(ex)}), 400

@app.route("/decrypt", methods=["POST"])
def decrypt():
    data = request.get_json()
    try:
        d = int(data["d"])
        n = int(data["n"])
        cipher_blocks = data["cipher"]
        plain_blocks = decrypt_blocks(cipher_blocks, d, n)
        plain = blocks_to_text(plain_blocks)
        return jsonify({"text": plain})
    except Exception as ex:
        return jsonify({"error": str(ex)}), 400

if __name__ == "__main__":
    app.run(debug=True)
