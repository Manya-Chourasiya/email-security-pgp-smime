# PGP Email Security System

A cybersecurity-focused project demonstrating secure email communication using PGP (Pretty Good Privacy).

The project implements encryption, decryption, digital signatures, authentication, and secure message transmission using public-key cryptography.

---

## Note

This repository contains the PGP implementation developed as part of an academic Email Security project.

The complete course project also included an S/MIME implementation, which is maintained separately.

---

## Features

* RSA Key Generation
* Email Encryption & Decryption
* Digital Signatures
* Sender Authentication
* Integrity Verification
* Hybrid Encryption Model
* AES-256 GCM Encryption
* Base64 Encoded Secure Transmission

---

## Technologies Used

* Python
* GnuPG
* Kleopatra
* RSA Cryptography
* AES-256 GCM
* SHA-256
* SMTP
* Public Key Infrastructure Concepts

---

## Concepts Demonstrated

* Public Key Cryptography
* Hybrid Encryption
* Authentication
* Confidentiality
* Integrity Verification
* Digital Signatures
* Secure Email Communication
* Cryptographic Key Management

---

## Project Structure

```bash
key_generation.py          # RSA key generation
pgp_send_mail.py           # Encrypt, sign and send email
pgp_receive_decrypt.py     # Decrypt and verify email
Project_Report.pdf         # Project documentation
.gitignore                 # Excludes sensitive files
```

---

## Security Note

Private RSA keys and PEM files are intentionally excluded from this repository for security reasons.

Generate your own RSA key pairs before running the project.

The .gitignore file prevents accidental upload of sensitive cryptographic material.

---

## How It Works

### Key Generation

1. Generate RSA public and private key pairs.
2. Share public keys with communication partners.
3. Keep private keys secure.

### Sender Workflow

1. Generate a random AES-256 session key.
2. Encrypt the message using AES-GCM.
3. Encrypt the AES key using the receiver's RSA public key.
4. Sign the encrypted message using the sender's RSA private key.
5. Send the encrypted packet.

### Receiver Workflow

1. Receive encrypted message.
2. Decrypt AES session key using receiver private key.
3. Verify sender signature using sender public key.
4. Decrypt message using recovered AES key.
5. Display original plaintext.

---

## Cryptographic Algorithms Used

| Algorithm   | Purpose                           |
| ----------- | --------------------------------- |
| RSA-2048    | Key Exchange & Digital Signatures |
| AES-256 GCM | Message Encryption                |
| SHA-256     | Signature Hashing                 |
| Base64      | Secure Message Encoding           |

---
## Screenshots

### Encryption & Email Transmission

![Encryption Process](screenshots/encryption-process.png)

### Decryption & Signature Verification

![Decryption Verification](screenshots/decryption-verification.png)

### Encrypted Email Received in Gmail

![Encrypted Email](screenshots/encrypted-email-gmail.png)

## Learning Outcomes

This project helped in understanding:

* Practical implementation of PGP
* Secure email communication
* Hybrid cryptographic systems
* Encryption and decryption workflows
* Digital signatures and authentication
* Real-world cybersecurity practices
* Cryptographic key management

---

## Future Enhancements

* GUI-based PGP client
* Automated key exchange
* Multi-user support
* Secure contact management
* Email client integration

---

## Author

Manya Chourasiya
