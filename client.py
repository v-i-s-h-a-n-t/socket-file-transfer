# Group Members
# Anav Chand - S11221203
# Vishant Kumar - S11230430

import socket

IP = "127.0.0.1"
PORT = 5000
ADDR = (IP, PORT)
SIZE = 1024
FORMAT = "utf-8"


class FileClient:
    def __init__(self):
        self.addr = ADDR
        self.size = SIZE
        self.format = FORMAT

    def receive_header(self, sock: socket.socket) -> tuple[str, bytes]:
        # Read the response from the server
        buffer = b""
        while b"\n" not in buffer:
            chunk = sock.recv(self.size)
            if not chunk:
                raise ConnectionError("Connection closed before header was received.")
            buffer += chunk
        header, remainder = buffer.split(b"\n", 1)
        return header.decode(self.format), remainder

    def print_progress(self, received: int, total: int) -> None:
        if total <= 0:
            return
        percent = min(100, int((received / total) * 100))
        print(f"\rDownload progress: {percent}%", end="", flush=True)

    def get_save_path(self, filename: str) -> str:
        # Save file as filename_downloaded.extension
        parts = filename.rsplit(".", 1)
        if len(parts) == 2:
            return f"{parts[0]}_downloaded.{parts[1]}"
        return f"{filename}_downloaded"

    def run(self) -> None:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            # Connect to the server
            client.connect(self.addr)
            print("Successfully connected to the server.")

            # Ask user which file to download
            filename = input("Enter filename to download from the server: ").strip()
            if not filename:
                print("No filename provided.")
                return

            # Send the requested filename to the server
            client.sendall(filename.encode(self.format))

            header, remainder = self.receive_header(client)
            status, payload = header.split("|", 1)

            if status != "OK":
                print(f"Server error: {payload}")
                return

            # Start receiving the file
            filesize = int(payload)
            save_path = self.get_save_path(filename)
            print(f"Requested file exists on the server!")
            print(f"Receiving file: {filename} ({filesize} bytes) -> {save_path}")

            received = 0
            with open(save_path, "wb") as f:
                # Write any data that came with the header
                if remainder:
                    f.write(remainder)
                    received += len(remainder)
                    self.print_progress(received, filesize)

                while received < filesize:
                    chunk = client.recv(self.size)
                    if not chunk:
                        raise ConnectionError("Connection lost during file transfer.")
                    f.write(chunk)
                    received += len(chunk)
                    self.print_progress(received, filesize)

            print()
            print("File transfer successful.")
        except ValueError:
            print("Client error: invalid server response.")
        except (OSError, ConnectionError) as err:
            print(f"Client error: {err}")
        finally:
            client.close()


if __name__ == "__main__":
    FileClient().run()