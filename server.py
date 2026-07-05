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


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()

    print("Serwer czeka na połączenie...")

    connection, address = server.accept()

    with connection:
        print("Połączono z:", address)

        size_data = receive_all(connection, 4)
        message_size = struct.unpack("!i", size_data)[0]

        binary_data = receive_all(connection, message_size)

        user = DaneUzytkownikaSerializer.deserialize(binary_data)

        print("Odebrane dane:")
        print(user)

        response = {
            "id": user["id"],
            "wiek": user["wiek"],
            "imie": "OK",
            "email": "Dane odebrane poprawnie"
        }

        response_binary = DaneUzytkownikaSerializer.serialize(response)
        connection.sendall(struct.pack("!i", len(response_binary)))
        connection.sendall(response_binary)