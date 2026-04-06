# Software Requirements Specification (SRS)
## File Transfer System using TCP Sockets

---

## 1. Introduction

### 1.1 Purpose
This document describes the requirements for a simple file transfer system developed using socket programming. The system enables a client to request and download files from a server over a network.

### 1.2 Scope
The system consists of two applications:
- A **server** that hosts files and responds to client requests
- A **client** that requests files and saves them locally

The system demonstrates concepts of:
- Client-server architecture
- TCP socket communication
- Reliable data transfer
- Basic progress monitoring

---

## 2. Overall Description

### 2.1 System Overview
The system operates over a TCP connection on localhost. The client sends a file request, and the server responds by either sending the file or returning an error message.

### 2.2 User Characteristics
- Basic knowledge of command-line usage
- Familiarity with running Python programs

### 2.3 Assumptions and Constraints
- Both server and client run on the same machine (127.0.0.1)
- Only one client is handled at a time
- Files must exist in the server’s working directory
- Python 3 is used

---

## 3. System Features

### 3.1 File Request Handling
**Description:**  
The client sends the name of a file to the server.

**Inputs:**
- File name (string)

**Outputs:**
- Server response (OK or ERROR)

---

### 3.2 File Existence Validation
**Description:**  
The server checks if the requested file exists.

**Behavior:**
- If file exists → send confirmation
- If not → send error message

---

### 3.3 File Transfer
**Description:**  
The server sends the requested file in chunks over TCP.

**Details:**
- File is read in fixed-size chunks (e.g., 1024 bytes)
- Data is transmitted until the full file is sent

---

### 3.4 File Reception and Storage
**Description:**  
The client receives file data and writes it to a local file.

**Behavior:**
- Data is written incrementally
- File is saved with the same or modified name

---

### 3.5 Progress Monitoring
**Description:**  
The client displays download progress.

**Behavior:**
- Progress is calculated using file size and received bytes
- Displayed as a percentage (e.g., 45%)

---

### 3.6 Error Handling
**Description:**  
The system handles errors gracefully.

**Examples:**
- File not found
- Connection failure
- File read/write errors

---

## 4. External Interface Requirements

### 4.1 User Interface
- Command-line interface
- Console messages for:
  - Connection status
  - Errors
  - Progress updates
  - Completion messages

---

### 4.2 Hardware Interface
- Standard computer with network capability (localhost)

---

### 4.3 Software Interface
- Python 3
- Socket library (`socket`)

---

## 5. Functional Requirements

| ID | Requirement |
|----|------------|
| FR1 | The server must listen for incoming client connections |
| FR2 | The client must connect to the server using TCP |
| FR3 | The client must send a file request |
| FR4 | The server must verify file existence |
| FR5 | The server must send a response (OK or ERROR) |
| FR6 | The server must send file size before data transfer |
| FR7 | The server must send file data in chunks |
| FR8 | The client must receive and store file data |
| FR9 | The client must display download progress |
| FR10 | The system must display success/failure messages |

---

## 6. Non-Functional Requirements

### 6.1 Performance
- File transfer should be efficient for small to medium files
- Minimal delay on localhost

### 6.2 Reliability
- TCP ensures reliable delivery
- No data loss during transfer

### 6.3 Usability
- Simple command-line interaction
- Clear messages for users

### 6.4 Maintainability
- Code should be modular and well-commented

---

## 7. System Workflow

1. Server starts and listens on port 5000
2. Client connects to server
3. Client sends file name
4. Server checks file:
   - If exists → send OK + file size + file data
   - If not → send error message
5. Client receives data and saves file
6. Client displays progress
7. Both display completion message

---

## 8. Future Enhancements (Optional)

- Support multiple clients (multi-threading)
- Add GUI interface
- Support remote connections (non-localhost)
- Add encryption (secure transfer)

---

## 9. Conclusion

This system demonstrates fundamental networking concepts including socket programming, reliable data transfer, and client-server interaction through a practical file transfer application.
