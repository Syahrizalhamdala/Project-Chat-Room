import socket
import threading

# Konfigurasi client
HOST = '127.0.0.1'  # harus sama dengan server
PORT = 5050

# Membuat socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

def terima_pesan():
    while True:
        try:
            pesan = client_socket.recv(1024).decode('utf-8')
            if pesan:
                print(f"\n{pesan}")
            else:
                break
        except:
            print("Terputus dari server.")
            client_socket.close()
            break

# Jalankan thread untuk menerima pesan
thread_terima = threading.Thread(target=terima_pesan)
thread_terima.start()

# Kirim pesan ke server
while True:
    try:
        pesan = input("")
        if pesan.lower() == 'exit':
            client_socket.close()
            break
        client_socket.send(pesan.encode('utf-8'))
    except:
        break
