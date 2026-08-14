from Crypto.Cipher import DES
from Crypto.Util.Padding import pad
import socket

HOST = '127.0.0.1'
PORT = 5050

KEY = b'8bytekey'

# Read the 1MB file
with open('sample1mb.txt', 'rb') as f:
    plaintext = f.read()

print('Plaintext size:', len(plaintext), 'bytes')

# Encrypt using DES
cipher = DES.new(KEY, DES.MODE_ECB)
ciphertext = cipher.encrypt(pad(plaintext, DES.block_size))

print('Ciphertext size:', len(ciphertext), 'bytes')

# Connect to server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Send file size first
client.send(str(len(ciphertext)).encode())
client.recv(16)

# Send encrypted file
client.sendall(ciphertext)

print('Encrypted 1MB file sent successfully.')

client.close()