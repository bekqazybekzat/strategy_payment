import socket
import threading
import datetime

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1', 12345))
server_socket.listen()

print("Server started")

clients = []
nicknames = []


def handle_client(client):
    while True:
        try:
            message = client.recv(1024).decode()
            index = clients.index(client)
            nickname = nicknames[index]

            current_time = datetime.datetime.now()
            full_message = f"[{current_time}] {nickname}: {message}"
            print(full_message)

            for c in clients:
                c.send(full_message.encode())

        except:
            index = clients.index(client)
            clients.remove(client)
            nickname = nicknames[index]
            nicknames.remove(nickname)
            client.close()
            break


def receive():
    while True:
        client, addr = server_socket.accept()
        print("Connected:", addr)

        client.send("NICK".encode())
        nickname = client.recv(1024).decode()

        nicknames.append(nickname)
        clients.append(client)

        print(f"{nickname} joined the chat")

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()


receive()
