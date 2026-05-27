import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

print("=" * 60)
print("PGP EMAIL DECRYPTION & SIGNATURE VERIFICATION")
print("=" * 60)

print("\nPaste the ENCRYPTED EMAIL CONTENT below.")
print("When finished, press ENTER on an empty line.\n")

# -------- TAKE MULTI-LINE INPUT FROM USER --------
lines = []
while True:
    line = input()
    if line.strip() == "":
        break
    lines.append(line)

packet_b64 = "".join(lines)

# -------- CLEAN BASE64 STRING --------
packet_b64 = packet_b64.strip().replace(" ", "").replace("\n", "")

print("\nLength of received encrypted data:", len(packet_b64))

# -------- BASE64 DECODE SAFELY --------
try:
    data = base64.b64decode(packet_b64)
except Exception as e:
    print("\n ERROR: Invalid Base64 data")
    print("Reason:", e)
    print("\nMake sure you copied the FULL encrypted email content.")
    exit()

# -------- LOAD KEYS --------
try:
    with open("receiver_private.pem", "rb") as f:
        receiver_private = serialization.load_pem_private_key(f.read(), None)

    with open("sender_public.pem", "rb") as f:
        sender_public = serialization.load_pem_public_key(f.read())
except FileNotFoundError:
    print("\n ERROR: Key files not found")
    print("Make sure these files exist in the same folder:")
    print(" - receiver_private.pem")
    print(" - sender_public.pem")
    exit()

# -------- SPLIT PGP PACKET --------
try:
    nonce = data[:12]
    encrypted_key = data[12:268]     # RSA 2048 encrypted AES key
    signature = data[268:524]        # RSA signature
    ciphertext = data[524:]
except Exception:
    print("\n ERROR: Corrupted encrypted packet")
    exit()

# -------- DECRYPT AES KEY --------
try:
    aes_key = receiver_private.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
except Exception:
    print("\n ERROR: AES key decryption failed")
    print("This message is NOT intended for this receiver.")
    exit()

# -------- VERIFY SIGNATURE --------
try:
    sender_public.verify(
        signature,
        ciphertext,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
except Exception:
    print("\n ERROR: Signature verification FAILED")
    print("Message integrity compromised or sender not authentic.")
    exit()

# -------- DECRYPT MESSAGE --------
try:
    aesgcm = AESGCM(aes_key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
except Exception:
    print("\n ERROR: Message decryption failed")
    exit()

# -------- SUCCESS OUTPUT --------
print("\n" + "=" * 60)
print("✅ SIGNATURE VERIFIED")
print("✅ MESSAGE AUTHENTICATED")
print("✅ MESSAGE DECRYPTED SUCCESSFULLY")
print("=" * 60)

print("\nDecrypted Email Message:\n")
print(plaintext.decode())

print("\n" + "=" * 60)
