# Group Members
# Anav Chand - S11221203
# Vishant Kumar - S11230430

import os
import socket

IP = "127.0.0.1"
PORT = 5000
ADDR = (IP, PORT)
SIZE = 1024
FORMAT = "utf-8"


class FileServer:
    def __init__(self):
        self.addr = ADDR
        self.size = SIZE
        self.format = FORMAT
    
    def run(self) -> None:
        try:
            # Start the server and wait for a connection
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
                server.bind(self.addr)
                server.listen()
                print("Server is waiting for connection.....")
                conn, addr = server.accept()
                self.handle_client(conn, addr)
        except OSError as err:
            print(f"Server error: {err}")

    def print_progress(self, sent: int, total: int) -> None:
        if total <= 0:
            return
        percent = min(100, int((sent / total) * 100))
        print(f"\rSending progress: {percent}%", end="", flush=True)

    def handle_client(self, conn: socket.socket, addr: tuple[str, int]) -> None:
        print(f"Client has connected from IP: {addr[0]}. Server is ready for communication.")
        with conn:
            # Get the filename the client wants
            request = conn.recv(self.size).decode(self.format).strip()
            print(f"Client has requested file: {request}")

            # Check if file exists
            if not request or not os.path.isfile(request):
                conn.sendall("ERROR|file does not exist\n".encode(self.format))
                print("Requested file does not exist. Sent error message to client.")
                return

            # Send file size first
            filesize = os.path.getsize(request)
            conn.sendall(f"OK|{filesize}\n".encode(self.format))
            print(f"Requested file exists! Initiating file transfer...")
            print(f"Sending file: {request} ({filesize} bytes)")

            # Send the file in chunks
            sent = 0
            with open(request, "rb") as f:
                while True:
                    chunk = f.read(self.size)
                    if not chunk:
                        break
                    conn.sendall(chunk)
                    sent += len(chunk)
                    self.print_progress(sent, filesize)

            print()
            print("File transfer successful.")


if __name__ == "__main__":
    FileServer().run()