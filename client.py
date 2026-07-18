# Importing libraries
import socket
import tkinter as tk

# Connection to server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 5000

client.connect((host,port))

# Sending messages to server

def send_message():
    message = entry.get()
    client.send(message.encode())
    chat_box.insert(tk.END, "Client: " + message + "\n")
    entry.delete(0, tk.END)

# Receive message from server
def receive_message():
    message = client.recv(1024).decode()
    chat_box.insert(tk.END, "Server: " + message + "\n")

# Window

window = tk.Tk()
window.title("Client")

chat_box = tk.Text(window, height=15, width=45)
chat_box.pack()

entry = tk.Entry(window, width=40)
entry.pack()

send_btn = tk.Button(window, text="Send", command= send_message)
send_btn.pack()

receive_btn = tk.Button(window, text = "Receive", command=receive_message)
receive_btn.pack()

window.mainloop()
client.close()