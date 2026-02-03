# server.py
import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

clients = []
lock = threading.Lock()


def recv_exact(conn, size):
    data = b""
    while len(data) < size:
        chunk = conn.recv(size - len(data))
        if not chunk:
            raise ConnectionError
        data += chunk
    return data


def recv_msg(conn):
    header = recv_exact(conn, 4)
    length = int.from_bytes(header, "big")
    body = recv_exact(conn, length)
    return body.decode("utf-8")


def send_msg(conn, msg):
    body = msg.encode("utf-8")
    header = len(body).to_bytes(4, "big")
    conn.sendall(header + body)


def broadcast(msg, sender=None):
    with lock:
        for c in clients:
            if c != sender:
                try:
                    send_msg(c, msg)
                except Exception:
                    pass


def handle_client(conn, addr):
    print(f"connected: {addr}")
    with lock:
        clients.append(conn)

    try:
        while True:
            msg = recv_msg(conn)
            print(f"{addr}: {msg}")
            broadcast(msg, sender=conn)
    except Exception:
        print(f"disconnected: {addr}")
    finally:
        with lock:
            if conn in clients:
                clients.remove(conn)
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"server listening on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        t = threading.Thread(target=handle_client, args=(conn, addr))
        t.start()


if __name__ == "__main__":
    main()
