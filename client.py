import socket
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5000
CHUNK_SIZE = 1024


def _receive_status(sock: socket.socket) -> str:
    """Read server status token: OK or ERROR."""
    first = sock.recv(2)
    if not first:
        raise ConnectionError("Server closed connection before sending status.")

    if first == b"OK":
        return "OK"

    # Server sends ERROR when file doesn't exist.
    # We already consumed first 2 bytes (likely 'ER'), so read the rest.
    remaining = sock.recv(3)
    token = (first + remaining).decode("utf-8", errors="ignore").strip().upper()
    return token


def _receive_filesize_and_prefetch(sock: socket.socket) -> tuple[int, bytes]:
    """
    Receive file size sent by server and return (size, prefetch_data).

    Because TCP is a stream, file size and first file bytes may arrive together.
    We parse leading ASCII digits as file size and return any remaining bytes
    as prefetched file payload.
    """
    data = sock.recv(4096)
    if not data:
        raise ConnectionError("Server closed connection before sending file size.")

    i = 0
    while i < len(data) and chr(data[i]).isdigit():
        i += 1

    if i == 0:
        raise ValueError("Invalid file size header from server.")

    filesize = int(data[:i].decode("utf-8"))
    prefetch = data[i:]
    return filesize, prefetch


def download_file(filename: str, save_as: str | None = None) -> None:
    target_path = Path(save_as) if save_as else Path(filename).name

    print(f"[CLIENT] Connecting to {HOST}:{PORT}...")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect((HOST, PORT))
            print("[CLIENT] Connected.")

            print(f"[CLIENT] Requesting file: {filename}")
            client_socket.sendall(filename.encode("utf-8"))

            status = _receive_status(client_socket)
            if status != "OK":
                print("[CLIENT] Server response: ERROR (file not found or request failed).")
                return

            filesize, prefetch = _receive_filesize_and_prefetch(client_socket)
            print(f"[CLIENT] File size: {filesize} bytes")
            print(f"[CLIENT] Saving as: {target_path}")

            bytes_received = 0
            with open(target_path, "wb") as out_file:
                if prefetch:
                    out_file.write(prefetch)
                    bytes_received += len(prefetch)

                while bytes_received < filesize:
                    chunk = client_socket.recv(CHUNK_SIZE)
                    if not chunk:
                        break
                    out_file.write(chunk)
                    bytes_received += len(chunk)

                    progress = min((bytes_received / filesize) * 100, 100) if filesize else 100
                    print(f"\r[CLIENT] Download progress: {progress:6.2f}%", end="")

            print()
            if bytes_received == filesize:
                print("[CLIENT] Download completed successfully.")
            else:
                print(
                    f"[CLIENT] Download incomplete. Expected {filesize} bytes, "
                    f"received {bytes_received} bytes."
                )

        except ConnectionRefusedError:
            print("[CLIENT] Connection failed: server is not running or refused connection.")
        except OSError as exc:
            print(f"[CLIENT] File/network error: {exc}")
        except ValueError as exc:
            print(f"[CLIENT] Protocol error: {exc}")


def main() -> None:
    filename = input("Enter filename to download from server: ").strip()
    if not filename:
        print("[CLIENT] No filename provided.")
        return

    save_choice = input("Save with same name? (Y/n): ").strip().lower()
    if save_choice == "n":
        save_as = input("Enter local output filename: ").strip()
        if not save_as:
            print("[CLIENT] Invalid output filename.")
            return
    else:
        save_as = None

    download_file(filename, save_as)


if __name__ == "__main__":
    main()
