import socket
import select
import struct
import json
import random
import sys
import string

if len(sys.argv) != 3:
    print("Hasznalat: python server.py <jaratszam> <json fajl>")
    sys.exit(1)

jaratszam = sys.argv[1]
json_fajl = sys.argv[2]

unpacker = struct.Struct('32s 8s 8s')
server_addr = ('', 10000)
with open(json_fajl, "r") as f:
    data = json.load(f)
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(server_addr)
sock.listen(5)

inputs = [sock]
timeout = 1.0
while True:
    try:
        readables, _, _ = select.select(inputs, [], [], timeout)
        for s in readables:
            if s is sock:
                connection, client_info = sock.accept()
                print(f"Kapcsolodott: {client_info[0]}:{client_info[1]}")
                inputs.append(connection)
            else:
                msg = s.recv(unpacker.size)
                if not msg:
                    s.close()
                    print("Kliens kilepett")
                    inputs.remove(s)
                    continue
                unpacked_msg = unpacker.unpack(msg)
                action = unpacked_msg[0].decode().strip('\x00')
                id = unpacked_msg[1].decode().strip('\x00')
                card = unpacked_msg[2].decode().strip('\x00')
                print(f"Kliens kuldi: {unpacked_msg}")
                if action == "jegyvetel":
                    if id != jaratszam:
                        s.sendall("Sikertelen".encode())
                        print("Kuldott uzenet: Sikertelen")
                    else:
                        siker = True
                        if card != "00000000":
                            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
                                udp_serv_addr = ("localhost", 10001)
                                packer = struct.Struct('32s 8s')
                                try:
                                    values = ("escrow".encode(), card.encode())
                                    packed_v = packer.pack(*values)
                                    client.sendto(packed_v, udp_serv_addr)
                                    print("Kuldott uzenet banknak:", values)
                                    reply, _ = client.recvfrom(16)
                                    reply = reply.decode().strip('\x00')
                                    print ('Kapott valasz banktol:', reply)
                                    if reply == "Nem":
                                        siker = False
                                except socket.timeout:
                                    print("Hiba")
                                    sys.exit(1)
                                except socket.error as msg:
                                    print(msg)
                                    sys.exit(1)
                        if siker:
                            new_id = ''.join(random.choice(string.ascii_lowercase) for _ in range(8))
                            s.sendall(new_id.encode())
                            data["tickets"].append(new_id)
                            print(f"Kuldott uzenet: {new_id}")
                        else:
                            s.sendall("Sikertelen".encode())
                            print("Kuldott uzenet: Sikertelen")
                elif action == "bemutat":
                    if id in data["tickets"]:
                        s.sendall("Sikeres".encode())
                        print("Kuldott uzenet: Sikeres")
                    else:
                        s.sendall("Sikertelen".encode())
                        print("Kuldott uzenet: Sikertelen")
    except KeyboardInterrupt:
        for s in inputs:
            s.close()
        #print("Server closing")
        break