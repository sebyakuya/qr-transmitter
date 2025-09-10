import base64
import os.path

import cv2
from pyzbar import pyzbar

prefixes = set()

def read_qrs(input_file):
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Cannot open webcam")
        return

    print("Start capturing video...")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        # Detect QR codes in the frame
        barcodes = pyzbar.decode(frame)

        for barcode in barcodes:
            qr_data = base64.b64decode(barcode.data)
            if len(qr_data) > 20:
                qr_prefix = str(qr_data[:20])
                qr_prefix = qr_prefix.replace(":", "")
                chunk, total_chunks = qr_prefix.split("/")

                if qr_prefix not in prefixes:
                    print(qr_data)
                    prefixes.add(qr_prefix)
                    if not os.path.exists(f"qrcodes/{input_file}"):
                        os.mkdir(f"qrcodes/{input_file}")
                    filename = f"qrcodes/{input_file}/qr_{chunk}.txt"
                    with open(filename, 'wb') as f:
                        f.write(barcode.data)
                    print(f"Saved to {filename}")

    cap.release()


if __name__ == "__main__":
    read_qrs("test.7z.enc")
