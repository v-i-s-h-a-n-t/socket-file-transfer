# Socket File Transfer

A simple Python socket-based app for transferring a single file from a server to a client over TCP.

## Project Overview

This project demonstrates a basic client-server file transfer workflow:

1. The client connects to the server.
2. The client requests a file by name.
3. The server sends file metadata and streams file bytes.
4. The client saves the file locally.

## Project Files

- `fileserver.py`: Starts the TCP server, receives filename requests, and sends file contents.
- `client.py`: Connects to the server, requests a file, receives bytes, and writes them to `downloaded_<filename>`.

## How to Use

1. Place the file you want to share in the same directory as `fileserver.py`.
2. Start the server: `python fileserver.py`
3. In another terminal, run the client: `python client.py`
4. Enter the filename when prompted.
5. The downloaded file is saved as `downloaded_<filename>`.

## Core Features

- TCP socket communication on localhost.
- Simple request protocol using filename input.
- Header-based response (`OK|<filesize>` or `ERROR|...`).
- Chunked file transfer.
- Console percentage progress during send/receive.

## Configuration

Edit these constants in both `fileserver.py` and `client.py`:

- `IP` (default: `127.0.0.1`)
- `PORT` (default: `5000`)
- `SIZE` (chunk size, default: `1024`)
- `FORMAT` (string encoding, default: `utf-8`)

Make sure `IP` and `PORT` match between server and client.

## Authors

- [Anav Chand (S11221203)](https://github.com/anav5704)
- [Vishant Kumar (S11230430)](https://github.com/v-i-s-h-a-n-t)
