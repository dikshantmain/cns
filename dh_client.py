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
