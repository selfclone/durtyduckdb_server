import selectors
import socket
from router import Router

class Listener:

    def __init__(self):
        self.sel = selectors.DefaultSelector()
        self.sock = socket.socket()
        self.sock.bind(('localhost', 1234))
        self.sock.listen(100)
        self.sock.setblocking(False)
        self.sel.register(self.sock, selectors.EVENT_READ, self.accept)
        self._router = Router()
        print('service started')

    def accept(self, sock, mask):
        conn, addr = sock.accept()  # Should be ready
        print('accepted', conn, 'from', addr)
        conn.setblocking(False)
        self.sel.register(conn, selectors.EVENT_READ, self.read)

    def read(self, conn, mask):
        data = conn.recv(2000).decode()  # Should be ready
        if data:
            if data == 'close this socket':
                print('closing')
                self.sel.unregister(conn)
                conn.close()
                return

            res = self._router.route(data)
            conn.send(res.encode())  # Hope it won't block
        #else:
        #   print('closing')
        #  sel.unregister(conn)
        #  conn.close()

    def start(self):
        while True:
            events = self.sel.select()
            for key, mask in events:
                callback = key.data
                callback(key.fileobj, mask)

l  = Listener()
l.start()