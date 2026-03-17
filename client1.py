import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 12345))

nickname = input("Choose your nickname: ")

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            if message == "NICK":
                client.send(nickname.encode())
            else:
                print(message)
        except:
            client.close()
            break

def write():
    while True:
        message = input()
        client.send(message.encode())

threading.Thread(target=receive).start()
threading.Thread(target=write).start()
