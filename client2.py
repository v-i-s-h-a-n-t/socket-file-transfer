import socket
from tqdm import tqdm

IP = '127.0.0.1'
PORT = 5000
ADDR = (IP, PORT)
SIZE = 1024
FORMAT = 'utf-8'


def receive_header(sock: socket.socket) -> tuple[str, bytes]:
    buffer = b''
    while b'\n' not in buffer:
        chunk = sock.recv(SIZE)
        if not chunk:
            raise ConnectionError('Connection closed before header was received.')
        buffer += chunk
    header, remainder = buffer.split(b'\n', 1)
    return header.decode(FORMAT), remainder


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(ADDR)
    print('Connected to the server.')

    filename = input('Enter filename to download from server: ').strip()
    if not filename:
        print('No filename provided.')
        return

    client.sendall(filename.encode(FORMAT))
    header, remainder = receive_header(client)

    status, payload = header.split('|', 1)
    if status != 'OK':
        print(f'Server error: {payload}')
        client.close()
        return

    filesize = int(payload)
    save_path = f'recv_{filename}'
    print(f'Receiving {filename} ({filesize} bytes) -> {save_path}')

    received = 0
    progress_bar = tqdm(total=filesize, desc=f'Receiving {filename}', unit='B', unit_scale=True, unit_divisor=SIZE)
    with open(save_path, 'wb') as f:
        if remainder:
            f.write(remainder)
            received += len(remainder)
            progress_bar.update(len(remainder))

        while received < filesize:
            chunk = client.recv(SIZE)
            if not chunk:
                break
            f.write(chunk)
            received += len(chunk)
            progress_bar.update(len(chunk))
    progress_bar.close()

    client.close()
    if received == filesize:
        print('File was received successfully.')
    else:
        print(f'Transfer incomplete: expected {filesize}, got {received}.')

if __name__ == "__main__":
    main()