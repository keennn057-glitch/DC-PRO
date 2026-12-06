
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 6000))
server.listen(1)

print("RPC Server started")

client, address = server.accept()

msg = client.recv(1024).decode()

print("Client:", msg)

response = "Server received: " + msg

client.send(response.encode())

client.close()
server.close()
