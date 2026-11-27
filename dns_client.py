
import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))

    domain = input("Enter Domain Name: ")

    client.sendall(domain.encode())

    response = client.recv(1024).decode()

    print("\nDNS Server Response:")
    print(response)

except ConnectionRefusedError:
    print("Server is not running!")

except OSError as error:
    print("Network Error:", error)

finally:
    client.close()
