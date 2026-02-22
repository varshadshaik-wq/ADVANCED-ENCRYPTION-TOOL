# ADVANCED-ENCRYPTION-TOOL

"COMPANY": CODTECH IT SOLUTIONS
*NAME*: SHAIK VARSHAD
"INTERN ID*:CTIS2404
"DOMAIN*: CYBER SECURITY & ETHICAL HACKING
"DURATION*: 8 WEEEKS
"MENTOR*: NEELA SANTOSH

# Advanced Encryption Tool (AES-256)

## Overview

This project is a **robust file encryption and decryption application** built using Python. It leverages the **AES-256 encryption standard**, which is considered one of the most secure symmetric encryption algorithms. The tool allows users to encrypt sensitive files such as text documents, PDFs, images, and more, ensuring data privacy and security.

The application includes a **user-friendly GUI** using Python's `tkinter`, making it accessible even for users with no technical background. With a simple interface, you can select files, enter a password, and perform encryption or decryption with just a few clicks.

---

## Features

1. **AES-256 Encryption**: Utilizes a 256-bit key for strong encryption.
2. **Secure Key Derivation**: Passwords are converted to encryption keys using `PBKDF2` with SHA256 and a unique salt.
3. **File Compatibility**: Supports all file types.
4. **GUI Interface**: Browse files, enter a password, and encrypt/decrypt easily.
5. **Cross-Platform**: Runs on Windows, macOS, and Linux with Python installed.
6. **Safe Storage**: Encryption stores a combination of salt, IV, and ciphertext to ensure uniqueness and security.

---

## How It Works

1. **Password-Based Key Generation**: 
   - User provides a password.
   - PBKDF2 derives a strong 32-byte key from the password and a random salt.
2. **AES Encryption**: 
   - Uses CBC (Cipher Block Chaining) mode with a random Initialization Vector (IV).
   - File data is padded to match AES block size and encrypted.
3. **File Structure**: 
   - The encrypted file stores `salt + IV + ciphertext`.
   - This ensures decryption is possible with only the correct password.
4. **Decryption**: 
   - Extract salt and IV from the encrypted file.
   - Regenerate the key using the password.
   - Decrypt the ciphertext and remove padding to restore the original file.

---
# Output

<img width="1903" height="1013" alt="Image" src="https://github.com/user-attachments/assets/25ff5cf5-be27-43ce-bce0-f5e065864dbf" />

<img width="1917" height="1020" alt="Image" src="https://github.com/user-attachments/assets/47ff8655-c326-42d6-a4f2-92eaeb649be7" />
