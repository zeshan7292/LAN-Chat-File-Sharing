
import socket
import threading
import json
import os
import hashlib

host = "127.0.0.1"
port = 5000

CHUNK_SIZE = 4096

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

send_lock = threading.Lock()

os.makedirs("downloads", exist_ok=True)


def send_message(message):
    with send_lock:
        client.sendall(
            (json.dumps(message) + "\n").encode("utf-8")
        )


def receive_message():
    data = b""

    while True:
        part = client.recv(1)

        if not part:
            return None

        if part == b"\n":
            return json.loads(data.decode("utf-8"))

        data += part


def receive_file(filename, size, file_hash):

    path = os.path.join("downloads", filename)

    received = 0
    sha = hashlib.sha256()

    with open(path, "wb") as file:

        while received < size:

            chunk = client.recv(
                min(CHUNK_SIZE, size - received)
            )

            if not chunk:
                raise ConnectionError("File transfer interrupted")

            file.write(chunk)
            sha.update(chunk)
            received += len(chunk)

    if sha.hexdigest() == file_hash:

        print("\nFile downloaded successfully:", filename)
        print("SHA-256 verification successful!")

    else:

        os.remove(path)
        print("\nFile integrity check failed!")


def receive_messages():

    while True:

        try:

            data = receive_message()

            if not data:
                print("\nServer disconnected.")
                break

            if data["type"] == "chat":

                print("\n" + data["message"])

            elif data["type"] == "error":

                print("\n" + data["message"])

            elif data["type"] == "file_start":

                filename = data["filename"]
                size = data["size"]
                file_hash = data["sha256"]

                print("\nDownloading:", filename)

                receive_file(filename, size, file_hash)

        except (OSError, ValueError, KeyError, ConnectionError) as error:

            print("\nConnection error:", error)
            break


def send_file(filepath):

    if not os.path.isfile(filepath):

        print("File not found!")
        return

    filename = os.path.basename(filepath)
    size = os.path.getsize(filepath)

    sha = hashlib.sha256()

    with open(filepath, "rb") as file:

        while True:

            chunk = file.read(CHUNK_SIZE)

            if not chunk:
                break

            sha.update(chunk)

    file_hash = sha.hexdigest()

    header = {
        "action": "upload",
        "filename": filename,
        "size": size,
        "sha256": file_hash
    }

    with send_lock:

        client.sendall(
            (json.dumps(header) + "\n").encode("utf-8")
        )

        with open(filepath, "rb") as file:

            while True:

                chunk = file.read(CHUNK_SIZE)

                if not chunk:
                    break

                client.sendall(chunk)

    print("Sending file:", filename)


name = input("Enter your name: ")

send_message({
    "action": "join",
    "name": name
})

print("=====================================")
print("    CONNECTED TO LAN CHAT SERVER")
print("=====================================")

print("Commands:")
print("/who                 - Show connected users")
print("/send filepath       - Send a file")
print("/files               - Show shared files")
print("/get filename        - Download a file")
print("/quit                - Exit chat")

thread = threading.Thread(
    target=receive_messages,
    daemon=True
)

thread.start()


while True:

    try:

        message = input("You: ").strip()

        if not message:
            continue

        if message.lower() == "/quit":

            send_message({
                "action": "quit"
            })

            break

        elif message == "/who":

            send_message({
                "action": "chat",
                "message": "/who"
            })

        elif message == "/files":

            send_message({
                "action": "files"
            })

        elif message.startswith("/send "):

            filepath = message[6:].strip().strip('"')
            send_file(filepath)

        elif message.startswith("/get "):

            filename = message[5:].strip()

            send_message({
                "action": "download",
                "filename": filename
            })

        else:

            send_message({
                "action": "chat",
                "message": message
            })

    except (OSError, KeyboardInterrupt):

        break


client.close()
print("Disconnected from server.")
