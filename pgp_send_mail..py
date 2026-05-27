import smtplib, ssl, os, base64
from email.message import EmailMessage
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization
from getpass import getpass

# ---------- USER INPUT ----------
sender_email = input("Enter SENDER email address: ")
sender_password = getpass("Enter Gmail APP PASSWORD: ")
receiver_email = input("Enter RECEIVER email address: ")

message_text = input("Enter message to send: ").encode()

# ---------- LOAD KEYS ----------
with open("sender_private.pem", "rb") as f:
    sender_private = serialization.load_pem_private_key(f.read(), None)

with open("receiver_public.pem", "rb") as f:
    receiver_public = serialization.load_pem_public_key(f.read())

# ---------- AES ENCRYPT ----------
aes_key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)
aesgcm = AESGCM(aes_key)
ciphertext = aesgcm.encrypt(nonce, message_text, None)

# ---------- ENCRYPT AES KEY ----------
encrypted_key = receiver_public.encrypt(
    aes_key,
    padding.OAEP(
        mgf=padding.MGF1(hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# ---------- SIGN MESSAGE ----------
signature = sender_private.sign(
    ciphertext,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

# ---------- CREATE PGP PACKET ----------
packet = base64.b64encode(
    nonce + encrypted_key + signature + ciphertext
).decode()

# ---------- SEND EMAIL ----------
email = EmailMessage()
email["From"] = sender_email
email["To"] = receiver_email
email["Subject"] = "PGP Secure Email (Python)"
email.set_content(packet)

context = ssl.create_default_context()
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls(context=context)
    server.login(sender_email, sender_password)
    server.send_message(email)

print("\nPGP encrypted email sent successfully!")
