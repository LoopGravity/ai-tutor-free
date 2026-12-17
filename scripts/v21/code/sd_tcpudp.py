"""TCP vs UDP on localhost with the stdlib socket module: streams need framing; datagrams keep boundaries but promise no delivery.
Runs offline on 127.0.0.1 only."""
import socket, struct, threading

# ---- TCP is a byte stream: two sends can arrive as one recv. Length-prefix framing restores message boundaries.
def tcp_demo(framed):
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM); srv.bind(("127.0.0.1", 0)); srv.listen(1); port = srv.getsockname()[1]
    got = []
    def server():
        conn, _ = srv.accept(); buf = b""
        while True:
            chunk = conn.recv(4096)
            if not chunk: break
            buf += chunk
        conn.close(); srv.close()
        if not framed: got.append(buf); return
        while buf:
            (n,) = struct.unpack("!I", buf[:4]); got.append(buf[4:4 + n]); buf = buf[4 + n:]
    t = threading.Thread(target=server); t.start()
    c = socket.create_connection(("127.0.0.1", port))
    for msg in (b"hello", b"world"):
        c.sendall(struct.pack("!I", len(msg)) + msg if framed else msg)
    c.close(); t.join(5); return got
print("TCP without framing:", tcp_demo(False)); print("TCP with 4-byte length prefix:", tcp_demo(True))
assert tcp_demo(True) == [b"hello", b"world"] and tcp_demo(False) == [b"helloworld"]

# ---- UDP keeps datagram boundaries; no connection, no retransmission, no ordering. The app must add what it needs.
rx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); rx.bind(("127.0.0.1", 0)); rx.settimeout(1.0)
tx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
for seq, msg in enumerate((b"hello", b"world")): tx.sendto(struct.pack("!H", seq) + msg, rx.getsockname())
recv = [rx.recvfrom(2048)[0] for _ in range(2)]
print("UDP datagrams:", [(struct.unpack("!H", d[:2])[0], d[2:]) for d in recv])
assert sorted(d[2:] for d in recv) == [b"hello", b"world"]
# Application-level loss handling over UDP: sequence numbers reveal a gap that TCP would have repaired for you.
seen = [0, 1, 3, 4]; missing = sorted(set(range(max(seen) + 1)) - set(seen)); print("gap detected, request resend of:", missing)
assert missing == [2]
rx.close(); tx.close()
