import socket
import os

HOST = '127.0.0.1'
PORT = 5000
CHUNK_SIZE = 1024

def start_server():
    print("[SERVER] Creating server socket...")
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    print(f"[SERVER] Binding to {HOST}:{PORT}...")
    server_socket.bind((HOST, PORT))
    
    print("[SERVER] Listening for connections...")
    server_socket.listen(1)
    
    print("[SERVER] Waiting for client connection...")
    client_socket, addr = server_socket.accept()
    print(f"[SERVER] Client connected from {addr}")
    
    try:
        print("[SERVER] Receiving filename request...")
        filename = client_socket.recv(1024).decode('utf-8').strip()
        print(f"[SERVER] Client requested file: {filename}")
        
        if os.path.isfile(filename):
            print(f"[SERVER] File '{filename}' exists. Sending OK response.")
            client_socket.send(b"OK")
            
            filesize = os.path.getsize(filename)
            print(f"[SERVER] Sending file size: {filesize} bytes")
            client_socket.send(str(filesize).encode('utf-8'))
            
            print(f"[SERVER] Streaming file in {CHUNK_SIZE}-byte chunks...")
            with open(filename, 'rb') as f:
                while True:
                    chunk = f.read(CHUNK_SIZE)
                    if not chunk:
                        break
                    client_socket.send(chunk)
            
            print("[SERVER] File transfer complete.")
        else:
            print(f"[SERVER] File '{filename}' not found. Sending ERROR response.")
            client_socket.send(b"ERROR")
            
    finally:
        client_socket.close()
        server_socket.close()
        print("[SERVER] Connections closed.")

if __name__ == "__main__":
    start_server()