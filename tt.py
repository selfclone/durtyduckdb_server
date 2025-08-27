import selectors
import socket

sel = selectors.DefaultSelector()

def accept(sock, mask):
    conn, addr = sock.accept()  # Should be ready
    print('accepted', conn, 'from', addr)
    conn.setblocking(False)
    sel.register(conn, selectors.EVENT_READ, read)

def read(conn, mask):
    data = conn.recv(1000).decode()  # Should be ready
    if data:
        if data == 'close this socket':
            print('closing')
            sel.unregister(conn)
            conn.close()
            return

        print('echoing', data)
        conn.send(('answer:' + data).encode())  # Hope it won't block
    #else:
     #   print('closing')
      #  sel.unregister(conn)
      #  conn.close()

sock = socket.socket()
sock.bind(('localhost', 1234))
sock.listen(100)
sock.setblocking(False)
sel.register(sock, selectors.EVENT_READ, accept)

while True:
    events = sel.select()
    for key, mask in events:
        callback = key.data
        callback(key.fileobj, mask)