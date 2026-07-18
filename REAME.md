# Python Chat Application

## Description

This project is a simple chat application made using Python Socket Programming. It allows a client and a server to send messages to each other. The interface is created using Tkinter.

## Features

- Client and server connection using sockets
- Two-way message sending
- Simple Tkinter GUI
- Displays sent and received messages
- Separate files for client and server
- Beginner-friendly code

## Files

- `server.py` - Starts the server and waits for the client to connect.
- `client.py` - Connects to the server and sends/receives messages.

## How to Run

1. Open the project folder.
2. Open two terminal windows.
3. Start the server.

```bash
python server.py
```

4. Start the client.

```bash
python client.py
```

5. Type a message and click **Send**.
6. Click **Receive** on the other window to view the message.

## Example

Client:

```
Hello Server
```

Server receives:

```
Client: Hello Server
```

Server:

```
Hello Client
```

Client receives:

```
Server: Hello Client
```

## Output

- The server accepts a client connection.
- Messages are exchanged between the client and server.
- Sent and received messages are displayed in both windows.

## Concepts Used

- Python
- Socket Programming
- Client-Server Communication
- Tkinter GUI

## Note

This is a basic chat application created for learning purposes. It is not a real-time chat application. Messages are received when the **Receive** button is clicked.