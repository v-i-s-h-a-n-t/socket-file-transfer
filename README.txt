Socket File Transfer
--------------------
Group Members
-------------
Anav Chand - S11221203
Vishant Kumar - S11230430

A simple Python socket-based app for transferring a single file from a server to a client over TCP.

Project Overview
----------------

This project demonstrates a basic client-server file transfer workflow:

1. The client connects to the server.
2. The client requests a file by name.
3. The server sends file metadata and streams file bytes.
4. The client saves the file locally.

Project Files
-------------

- fileserver.py: Starts the TCP server, receives filename requests, and sends file contents.
- client.py: Connects to the server, requests a file, receives bytes, and writes them to <filename>_downloaded.

How to Use
----------

1. Place the file you want to share in the same directory as fileserver.py.
2. Start the server: python fileserver.py
3. In another terminal, run the client: python client.py
4. Enter the filename when prompted.
5. The downloaded file is saved as <filename>_downloaded.

Core Features
-------------

- TCP socket communication on localhost.
- Simple request protocol using filename input.
- Header-based response (OK|<filesize> or ERROR|...).
- Chunked file transfer.
- Console percentage progress during send/receive.

Configuration
-------------

Edit these constants in both fileserver.py and client.py:

- IP (default: 127.0.0.1)
- PORT (default: 5000)
- SIZE (chunk size, default: 1024)
- FORMAT (string encoding, default: utf-8)

Make sure IP and PORT match between server and client.

References 
----------
1. Campbell, D. (2024, January 12). Client-Server socket programming example in Python. PubNub.
 https://www.pubnub.com/blog/python-socket-programming-client-server/
2. Fadheli, A. (2019, August 19). How to Transfer Files in the Network using Sockets in Python - The Python Code.
 https://thepythoncode.com/article/send-receive-files-using-sockets-python
3. GeeksforGeeks. (2025, July 23). File Transfer using TCP Socket in Python. GeeksforGeeks.
 https://www.geeksforgeeks.org/python/file-transfer-using-tcp-socket-in-python/
4. Jennings, N. (2024, December 7). Socket programming in Python (Guide). https://realpython.com/python-sockets/
5. os.path — Common pathname manipulations. (n.d.). Python Documentation. https://docs.python.org/3/library/os.path.html
6. 7. Input and output. (n.d.). Python Documentation. https://docs.python.org/3/tutorial/inputoutput.html