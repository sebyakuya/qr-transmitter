import base64
import math
import os
from pathlib import Path

import segno


def generate_qr_codes_from_file(file_path, max_chunk_size=2100):
    """
    Reads a file, splits its content into chunks, and generates QR codes for each.

    Args:
    file_path (str): Path to the input file.
    output_dir (str): Directory where QR code images will be saved.
    max_chunk_size (int): Maximum size of each chunk in bytes.
    """
    output_dir = Path('qrcodes') / file_path.name
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Read the entire file content
    with open(file_path, 'rb') as f:
        data = f.read()

    total_size = len(data)
    total_chunks = math.ceil(total_size / max_chunk_size)

    print(f"Total file size: {total_size} bytes")
    print(f"Splitting into {total_chunks} chunks of up to {max_chunk_size} bytes each.")

    for i in range(total_chunks):
        start_index = i * max_chunk_size
        end_index = min(start_index + max_chunk_size, total_size)
        chunk_data = data[start_index:end_index]

        # Prepare data with index info for decoding
        # For example: "chunk_index/total_chunks" + actual data
        header = f"{i + 1}/{total_chunks}".encode()
        while len(header) < 20:
            header += b':'

        data2 = header + chunk_data

        payload = base64.b32encode(data2)

        img = segno.make_qr(payload)

        # Save QR code image
        file_name = os.path.join(output_dir, f"qr_chunk_{i + 1}.png")
        img.save(file_name, scale=5)
        print(f"Saved {file_name} (chunk {i + 1} of {total_chunks})")


if __name__ == "__main__":
    input_file = Path("encrypted_files/test.7z.enc")  # Replace with your filename
    generate_qr_codes_from_file(input_file)
    print("QR code generation complete.")
