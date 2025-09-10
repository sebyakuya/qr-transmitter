import base64
import os
import secrets
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def derive_key(passphrase, salt):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32,
                      salt=salt, iterations=100000).derive(passphrase)


def encrypt_file(file_path):
    output_dir = "encrypted_files"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    passphrase = input("Write pass: ").encode()

    filename = os.path.basename(file_path)
    print(f"Encrypting {filename}...")

    salt = secrets.token_bytes(16)
    iv = secrets.token_bytes(12)
    key = derive_key(passphrase, salt)

    with open(file_path, 'rb') as f:
        data = f.read()

    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(iv, data, None)

    encrypted_file_path = os.path.join(output_dir, filename + '.enc')
    with open(encrypted_file_path, 'wb') as f:
        f.write(ciphertext)
    with open(encrypted_file_path + '.salt', 'w') as f:
        f.write(base64.b64encode(salt).decode('utf-8'))
    with open(encrypted_file_path + '.iv', 'w') as f:
        f.write(base64.b64encode(iv).decode('utf-8'))

    print(f"Encrypted {filename} to {encrypted_file_path}")
    return Path(encrypted_file_path)


if __name__ == "__main__":
    encrypt_file("test.7z")
    print("Encryption complete.")
