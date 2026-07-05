import socket
import struct
from generated_serializer import DaneUzytkownikaSerializer


HOST = "127.0.0.1"
PORT = 5000


def receive_all(connection, size):
    data = b""
    while len(data) < size:
        packet = connection.recv(size - len(data))
        if not packet:
            return None
        data += packet
    return data


user = {
    "id": 1,
    "wiek": 21,
    "imie": "Jakub Blihcarz",
    "email": "JakubBlicharz@interia.com"
}

binary_data = DaneUzytkownikaSerializer.serialize(user)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))

    client.sendall(struct.pack("!i", len(binary_data)))
    client.sendall(binary_data)

    size_data = receive_all(client, 4)
    response_size = struct.unpack("!i", size_data)[0]

    response_binary = receive_all(client, response_size)
    response = DaneUzytkownikaSerializer.deserialize(response_binary)

    print("Odpowiedź z serwera:")
    print(response)