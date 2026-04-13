import socket


client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(("localhost", 9999))
print("Connected to server")

while True:
    
    msg = input("You: ")
    client_socket.send(msg.encode())

    if msg.lower() == "exit":
        break

      
    data = client_socket.recv(1024).decode()
    print("Server:", data)

client_socket.close()