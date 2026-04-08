import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 65437

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Aktif di {HOST}:{PORT}. Menunggu client...\n")
        
        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Terhubung dengan {addr}")
            while True:
                data = conn.recv(1024).decode()
                if not data or data.lower() == 'exit':
                    print("\n[SERVER] Client keluar. Menutup server...")
                    break
                print(f"\n[SERVER Menerima]: {data}")
                
                jawaban = input("SERVER Membalas: ")
                conn.sendall(jawaban.encode())
                if jawaban.lower() == 'exit':
                    break

def run_client():
    # Beri jeda 1 detik agar Server siap duluan
    time.sleep(1)
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            print("[CLIENT] Terhubung ke Server!")
            while True:
                pesan = input("CLIENT Mengirim: ")
                s.sendall(pesan.encode())
                
                if pesan.lower() == 'exit':
                    break
                
                data = s.recv(1024).decode()
                if not data or data.lower() == 'exit':
                    print("\n[CLIENT] Server berhenti.")
                    break
                print(f"[CLIENT Menerima]: {data}")
        except ConnectionRefusedError:
            print("[CLIENT] Gagal terhubung. Pastikan server sudah siap.")

if __name__ == "__main__":
    # Membuat thread untuk server
    server_thread = threading.Thread(target=run_server)
    
    # Menjalankan server
    server_thread.start()
    
    # Menjalankan client di main thread
    run_client()
    
    # Menunggu server thread selesai sebelum menutup program
    server_thread.join()
    print("Program Selesai.")