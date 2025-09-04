import socket
import struct
import sys
import random
import string

if len(sys.argv) > 2:
    print("Hasznalat: python client.py (<jegy id>)")
    sys.exit(1)

server_addr = ('localhost', 10000)
packer = struct.Struct('32s 8s 8s')
if len(sys.argv) == 1:
    jaratszam = input("Adja meg a jarat szamat: ")
jegy_id = ""

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect(server_addr)
    if len(sys.argv) == 1:
        if random.randint(1,4) <= 3:
            values = ("jegyvetel".encode(), jaratszam.encode(), (''.join(random.choice(string.digits) for _ in range(8))).encode())
        else:
            values = ("jegyvetel".encode(), jaratszam.encode(), "00000000".encode())
        packed_jegyvetel = packer.pack(*values)
        client.sendall(packed_jegyvetel)
        print("Kliens kuldi:", values)
        response = client.recv(16).decode().strip('\x00')
        print("Szerver kuldi:", response)
        if response == "Sikertelen":
            sys.exit(1)
        else:
            jegy_id = response
    else:
        jegy_id = sys.argv[1]
    values = ("bemutat".encode(), jegy_id.encode(), "00000000".encode())
    packed_bemutat = packer.pack(*values)
    client.sendall(packed_bemutat)
    print("Kliens kuldi:", values)
    response = client.recv(16).decode().strip('\x00')
    print("Szerver kuldi:", response)