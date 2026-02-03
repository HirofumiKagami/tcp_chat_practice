# client.py
import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def recv_exact(sock, size):
    data = b""
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            raise ConnectionError
        data += chunk
    return data


def recv_msg(sock):
    header = recv_exact(sock, 4)
    length = int.from_bytes(header, "big")
    body = recv_exact(sock, length)
    return body.decode("utf-8")


def send_msg(sock, msg):
    body = msg.encode("utf-8")
    header = len(body).to_bytes(4, "big")
    sock.sendall(header + body)


def reader(sock):
    try:
        while True:
            msg = recv_msg(sock)
            print(msg)
    except Exception:
        print("connection closed")


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    t = threading.Thread(target=reader, args=(sock,), daemon=True)
    t.start()

    try:
        while True:
            msg = input()
            send_msg(sock, msg)
    except KeyboardInterrupt:
        pass
    finally:
        sock.close()


if __name__ == "__main__":
    main()
