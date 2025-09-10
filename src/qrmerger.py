import base64
import collections
import os

def merge_data(qr_codes_path, output_file):
    full = b""
    filelist = {}

    for file in os.listdir(qr_codes_path):
        with open(qr_codes_path + "/" + file, "rb") as f:
            data = f.read()

        order = int(file.replace("qr_b'", "").replace(".txt", ""))
        filelist[order] = data

    print(filelist.keys())
    filelist = collections.OrderedDict(sorted(filelist.items()))

    for k, v in filelist.items():
        qr_data = base64.b64decode(v)
        print(qr_data)
        print(len(qr_data))
        full += qr_data[20:]

    with open(output_file, "wb") as f:
        f.write(full)


if __name__ == '__main__':
    merge_data("qrcodes/test.7z.enc", "encrypted_files/test.7z.enc")