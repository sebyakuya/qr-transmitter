# qr-transmitter

An easy-to-use, undetectable QR-based communication channel

## What is this?

qr-transmitter is a Python project designed to facilitate covert communication using QR codes. It functions by encrypting and encoding data, generating QR codes for the encoded data, reading and decoding these QR codes, and finally reconstructing the original message or file. Here's an overview of its main components:

## TL;DR

* On one computer:
  * Create a .7z file or a single compressed file (the lighter the better)
  * Use enc.py to encrypt the file with a key, ensure the key is strong if the data is confidential
  * Use qrgen.py to generate a list of QR images. Each image is numerated
* On another computer:
  * Connect a webcam or a video recorder and run qrreader.py. Read every generated QR
  * Use qrmerger.py to generate the file from the QR data
  * Use dec.py to decode and decrypt the file (enter the same key)

Congrats! You just avoided any surveillance system in place to transmit sensitive data.

## What's inside?

1. **enc.py** – Encryption and Encoding

Purpose: Converts the original data into a secure, encoded format.

Process:
Takes input data (text or file).
Encrypts it (probably using a symmetric encryption algorithm).
Encodes the encrypted data into a format suitable for QR code generation (e.g., base64).

2. **qrgen.py** – QR Code Generation

Purpose: Creates QR codes from the encoded data.

Process:
Receives encoded data from enc.py.
Generates one or multiple QR codes if data is large.
Saves the QR codes as image files for transmission or display.

3. **qrreader.py** – Reading QR Codes

Purpose: Extracts encoded data from QR code images. 

Process:
Uses a camera or loads static images.
Scans the QR code(s) to retrieve the encoded information.
Outputs the extracted data for further processing.

4. **qrmerger.py** – Reassembling Data

Purpose: Combines multiple QR code segments into a single encoded data stream. 

Process:
Reads each piece obtained via qrreader.py.
Reassembles them in the correct order to reconstruct the full encoded message.
Prepares the data for decoding.

5. **dec.py** – Decoding and Decryption

Purpose: Restores the original data from the received, encoded, and encrypted form. 

Process:
Decodes the reassembled data (e.g., from base64).
Decrypts it using the symmetric key.
Outputs the original message or file.

## Summary

The workflow allows for secure, covert communication:

* Encrypt and encode your message/file with enc.py.
* Generate QR codes with qrgen.py.
* Transmit the QR codes visually or through images/scanners.
* Read each QR code with qrreader.py.
* Merge all parts with qrmerger.py.
* Decode and decrypt to retrieve the original data with dec.py.

This setup ensures that data remains protected and hidden until it reaches the intended recipient, who can reconstruct the original information through the same sequence of steps in reverse.


## Pull Requests

This can be improved a lot, I just did it quick. If you have suggestions let me know.

## Disclaimer

This software is provided for educational and informational purposes only. The author is not responsible for any misuse, illegal activities, or damages resulting from the use of this software. Users are solely responsible for adhering to all applicable laws and regulations in their jurisdiction. Use this tool responsibly.
