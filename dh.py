


#!/usr/bin/env python3
import socket, secrets, hashlib

HOST = "127.0.0.1"
PORT = 5000

def send_int(sock, n):
    b = n.to_bytes(4, "big")
    sock.sendall(b)

def recv_int(sock):
    b = sock.recv(4)
    return int.from_bytes(b, "big")

with socket.socket() as s:
    s.connect((HOST, PORT))

    # Receive DH parameters
    p = recv_int(s)
    g = recv_int(s)

    b = secrets.randbelow(p)
    B = pow(g, b, p)

    # Send B
    send_int(s, B)

    # Receive A
    A = recv_int(s)

    # Compute shared secret
    s_val = pow(A, b, p)
    key = hashlib.sha256(str(s_val).encode()).hexdigest()

    print("Shared key:", key)

















#server
#!/usr/bin/env python3
import socket, secrets, hashlib

HOST = "0.0.0.0"
PORT = 5000

p = 127  # tiny demo prime (replace with large prime for real usage)
g = 5

def send_int(conn, n):
    b = n.to_bytes(4, "big")
    conn.sendall(b)

def recv_int(conn):
    b = conn.recv(4)
    return int.from_bytes(b, "big")

with socket.socket() as s:
    s.bind((HOST, PORT))
    s.listen(1)
    print("Server listening...")

    conn, addr = s.accept()
    with conn:
        print("Connected:", addr)

        # Send DH parameters
        send_int(conn, p)
        send_int(conn, g)

        # Server keys
        a = secrets.randbelow(p)
        A = pow(g, a, p)

        # Receive B
        B = recv_int(conn)

        # Send A
        send_int(conn, A)

        # Compute shared secret
        s_val = pow(B, a, p)
        key = hashlib.sha256(str(s_val).encode()).hexdigest()

        print("Shared key:", key)
