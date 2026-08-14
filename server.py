from Crypto.Cipher import DES
from Crypto.Util.Padding import unpad
import socket

HOST = '127.0.0.1'
PORT = 5050
KEY = b'8bytekey'

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print('Server waiting for connection...')

conn, addr = server.accept()
print('Connected by', addr)

file_size = int(conn.recv(1024).decode())
conn.send(b'OK')

received = b''
while len(received) < file_size:
    chunk = conn.recv(4096)
    if not chunk:
        break
    received += chunk

cipher = DES.new(KEY, DES.MODE_ECB)
plaintext = unpad(cipher.decrypt(received), DES.block_size)

with open('received_1mb.txt', 'wb') as f:
    f.write(plaintext)

print('File received and decrypted successfully')