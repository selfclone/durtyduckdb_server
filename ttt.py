import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(('localhost',1234))

msg = 'hello from where'

sock.send(msg.encode())

answer = sock.recv(1000)
print(answer.decode())

sock.send(msg.encode())
answer = sock.recv(1000)
print(answer.decode())

sock.send('close this socket'.encode())

sock.close()