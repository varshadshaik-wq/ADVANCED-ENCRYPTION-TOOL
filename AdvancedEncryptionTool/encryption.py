# encryption.py
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256

# Generate AES-256 key from password
def generate_key(password, salt=None):
    if salt is None:
        salt = get_random_bytes(16)  # 16 bytes salt
    key = PBKDF2(password, salt, dkLen=32, count=1000000, hmac_hash_module=SHA256)
    return key, salt

# Encrypt a file
def encrypt_file(input_file, output_file, password):
    key, salt = generate_key(password.encode())
    cipher = AES.new(key, AES.MODE_CBC)
    with open(input_file, 'rb') as f:
        data = f.read()
    # Pad data to multiple of 16 bytes
    ciphertext = cipher.encrypt(pad(data, AES.block_size))
    # Save: salt + IV + ciphertext
    with open(output_file, 'wb') as f:
        f.write(salt + cipher.iv + ciphertext)

# Decrypt a file
def decrypt_file(input_file, output_file, password):
    with open(input_file, 'rb') as f:
        file_data = f.read()
    try:
        salt = file_data[:16]
        iv = file_data[16:32]
        ciphertext = file_data[32:]
        key, _ = generate_key(password.encode(), salt)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        # Unpad decrypted data safely
        data = unpad(cipher.decrypt(ciphertext), AES.block_size)
        with open(output_file, 'wb') as f:
            f.write(data)
    except ValueError:
        raise ValueError("Incorrect password or corrupted file.")