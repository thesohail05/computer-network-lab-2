
import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

try:
    while True:
        conn, address = server.accept()

        with conn:
            print("Connected by:", address)

            domain = conn.recv(1024).decode().strip()

            if not domain:
                response = "Please enter a domain name."
            else:
                try:
                    ip = socket.gethostbyname(domain)
                    response = f"Domain: {domain}\nIP Address: {ip}"

                except socket.gaierror:
                    response = "Error: Domain not found!"

            conn.sendall(response.encode())

            print(response)

except KeyboardInterrupt:
    print("\nServer stopped.")

finally:
    server.close()
