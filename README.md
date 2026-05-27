# Email Security Using PGP & S/MIME

A cybersecurity-focused project demonstrating secure email communication using PGP (Pretty Good Privacy) and S/MIME (Secure/Multipurpose Internet Mail Extensions).

This project implements both:
- Tool-based encryption/decryption
- Code-based simulation using Python and cryptographic concepts

---

## Features

### PGP Implementation
- RSA Key Generation
- Email Encryption & Decryption
- Digital Signatures
- Sender Authentication
- Integrity Verification
- Base64 Encoded Secure Transmission

### S/MIME Implementation
- X.509 Certificate-Based Encryption
- Digital Signing
- Secure Email Transmission
- OpenSSL-Based Verification
- Certificate Authority Trust Model

---

## Technologies Used

- Python
- OpenSSL
- GnuPG
- Kleopatra
- Thunderbird
- RSA Cryptography
- AES-256 GCM
- SHA-256
- SMTP over TLS

---

## Concepts Demonstrated

- Public Key Cryptography
- Hybrid Encryption
- Authentication
- Confidentiality
- Integrity Verification
- Digital Signatures
- Certificate-Based Security
- Email Security Protocols

---

## Project Structure

```bash
key_generation.py          # RSA key generation
pgp_send_mail.py           # Encrypt and send secure email
pgp_receive_decrypt.py     # Decrypt and verify email
Project_Report.pdf         # Complete project documentation
.gitignore                 # Prevents sensitive files from uploading
```

---

## Security Note

Private RSA keys and PEM certificate files are intentionally excluded from this repository for security reasons.

Generate your own keys before running the project.

---

## How It Works

### PGP Workflow
1. Generate RSA Key Pairs
2. Encrypt message using receiver public key
3. Sign message using sender private key
4. Send encrypted email
5. Receiver decrypts and verifies signature

### S/MIME Workflow
1. Generate/Import X.509 Certificates
2. Sign email using sender certificate
3. Encrypt email using receiver certificate
4. Send via SMTP
5. Receiver decrypts and verifies authenticity

---

## Learning Outcomes

This project helped in understanding:
- Real-world email security mechanisms
- Practical cryptography implementation
- PGP vs S/MIME trust models
- Secure communication protocols
- Encryption and digital signature workflows

---

## Author

Manya Chourasiya