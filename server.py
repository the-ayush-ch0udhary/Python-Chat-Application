# Importing the libraries
import socket
import tkinter as tk

# Server Socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 5000

server.bind((host, port))

server.listen(1)

print("Waiting for client...")

client_socket, address = server.accept()

print("Connected with:", address)

#Sending the message
def send_messages():
    message = entry.get()
    client_socket.send(message.encode())
    chat_box.insert(tk.END, "Server: "+ message + "\n")
    entry.delete(0, tk.END)

# Receive message 
def receive_message():
    message = client_socket.recv(1024).decode()

    chat_box.insert(tk.END, "Client: " + message + "\n")



# Window
window = tk.Tk()
window.title("Server")
chat_box = tk.Text(window, height=15, width =45)
chat_box.pack()

entry = tk.Entry(window, width=40)
entry.pack()

send_btn = tk.Button(window, text="Send", command = send_messages)
send_btn.pack()

receive_btn = tk.Button(window, text="Receive", command = receive_message)

receive_btn.pack()

window.mainloop()
client_socket.close()
server.close()