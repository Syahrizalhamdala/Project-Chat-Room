import socket
import threading

# Konfigurasi server
HOST = '127.0.0.1'  # localhost
PORT = 5050         # gunakan port yang belum dipakai

# Membuat socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

clients = []  # Menyimpan semua koneksi client
print(f"Server berjalan di {HOST}:{PORT}")

# Fungsi broadcast: kirim pesan ke semua client
def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                # Jika gagal kirim, hapus client dari daftar
                clients.remove(client)

# Fungsi untuk menangani tiap client
def handle_client(conn, addr):
    print(f"Terhubung dengan {addr}")
    conn.send("Selamat datang di chat room!\n".encode('utf-8'))
    while True:
        try:
            message = conn.recv(1024)
            if not message:
                break
            print(f"{addr} : {message.decode('utf-8')}")
            broadcast(message, conn)
        except:
            break

    print(f"{addr} terputus.")
    clients.remove(conn)
    conn.close()

# Loop utama server
while True:
    conn, addr = server_socket.accept()
    clients.append(conn)
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
    print(f"Jumlah client aktif: {len(clients)}")
