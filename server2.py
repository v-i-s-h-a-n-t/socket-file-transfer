import os
import socket
from tqdm import tqdm

IP = '127.0.0.1'
PORT = 5000
ADDR = (IP, PORT)
SIZE = 1024
FORMAT = 'utf-8'


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(ADDR)
    server.listen()
    print('Server is waiting to accept connection...')

    conn, addr = server.accept()
    print(f'Client connected from {addr[0]}:{addr[1]}')

    try:
        request = conn.recv(SIZE).decode(FORMAT).strip()
        print(f'Client has requested file: {request}')

        if not request or not os.path.isfile(request):
            conn.sendall(f'ERROR|File not found\n'.encode(FORMAT))
            print('Requested file not found. Sent ERROR.')
            return

        filesize = os.path.getsize(request)
        conn.sendall(f'OK|{filesize}\n'.encode(FORMAT))
        print(f'Sending {request} ({filesize} bytes)')

        sent = 0
        progress_bar = tqdm(total=filesize, desc=f'Sending {request}', unit='B', unit_scale=True, unit_divisor=SIZE)
        try:
            with open(request, 'rb') as f:
                while True:
                    chunk = f.read(SIZE)
                    if not chunk:
                        break
                    conn.sendall(chunk)
                    sent += len(chunk)
                    progress_bar.update(len(chunk))
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError) as exc:
            print(f'Client disconnected during transfer: {exc}')
            print(f'Sent {sent}/{filesize} bytes before disconnect.')
            return
        finally:
            progress_bar.close()

        print('File was sent successfully.')
    finally:
        conn.close()
        server.close()


if __name__ == '__main__':
    main()