import base64
import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def derive_key(passphrase, salt):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32,
                      salt=salt, iterations=100000).derive(passphrase)


def decrypt_directory(input_file):
    output_dir = "decrypted_files"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    passphrase = input("Write pass: ").encode()

    enc_file = input_file

    filename = os.path.basename(enc_file).replace('.enc', '')
    print(f"Decrypting {filename}...")

    with open(enc_file, 'rb') as f:
        ciphertext = f.read()
    with open(enc_file + '.salt', 'r') as f:
        salt_b64 = f.read()
    with open(enc_file + '.iv', 'r') as f:
        iv_b64 = f.read()
    key = derive_key(passphrase, base64.b64decode(salt_b64))

    try:
        data = AESGCM(key).decrypt(base64.b64decode(iv_b64), ciphertext, None)
    except Exception as e:
        print(f"Failed to decrypt {filename}: {e}")

    output_path = os.path.join(output_dir, filename)
    with open(output_path, 'wb') as f:
        f.write(data)


if __name__ == "__main__":
    decrypt_directory("encrypted_files/dpp2.7z.enc")
    print("Decryption complete.")
