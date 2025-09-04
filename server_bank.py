import socket
import random
import struct
unpacker = struct.Struct('32s 8s')
server_addr = ('localhost', 10001)
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(server_addr)
    server.settimeout(1.0)
    while True:
        try:
            data, client = server.recvfrom(unpacker.size)
            unp_data = unpacker.unpack(data)
            print('Kapott uzenet: ', unp_data)
            if random.randint(1,2) == 1:
                server.sendto("Igen".encode(), client)
                print("Kuldott uzenet: Igen")
            else:
                server.sendto("Nem".encode(), client)
                print("Kuldott uzenet: Nem")
        except socket.timeout:
            pass
        except socket.error as msg:
            print(msg)