import socket
import threading

clients = {}


def broadcast(message, sender):
    for client in list(clients):
        try:
            client.sendall(message.encode("utf-8"))
        except OSError:
            pass

def handle_client(connection, address):
    name_data = connection.recv(1024)
    name = name_data.decode("utf-8").strip()

    if not name:
        connection.close()
        return
    clients[connection] = name

    print(name, "joined the chat!")
    print("Total clients:", len(clients))

    while True:
        try:
            data = connection.recv(1024)

            if not data:
                break

            message = data.decode("utf-8").strip()

            if message == "/who":
                user_list = ", ".join(clients.values())

                if not user_list:
                    user_list = "No users connected"

                connection.sendall(
                    ("Connected users: " + user_list).encode("utf-8"))
                continue

            print(name + ":", message)
            broadcast(name + ": " + message, connection)
            
            if message.lower() == "/quit":
                break
        except OSError:
            break

    clients.pop(connection, None)
    connection.close()
    print(name, "left the chat.")



server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
port = 5000
host = "0.0.0.0"
server.bind((host, port))
server.listen()

print("=====================================")
print("     (LCS)..LAN CHAT SERVER")
print("=====================================")
print("Server is waiting for clients...")

while True:
    connection, address = server.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(connection, address)
    )

    thread.start()

print("Client connected")
print("Client address:", address)
thread = threading.Thread(target=receive_messages, daemon=True)
thread.start()


while True:
    message = input("Server: ")

    if message.lower() == "/quit":
        break

    connection.sendall(message.encode("utf-8"))



connection.close()
server.close()