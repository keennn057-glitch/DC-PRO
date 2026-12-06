
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 6000))

msg = input("You: ")

client.send(msg.encode())

response = client.recv(1024).decode()

print(response)

client.close()
