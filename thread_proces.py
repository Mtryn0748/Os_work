import threading
from multiprocessing import Process
import os
import time

# Thread'ler aynı kimliği paylaşırken, Process'ler farklı kimlik alır.
# Ortak İş Fonksiyonu
def is_yap(isim):
    pid = os.getpid() # İşlem Kimliği (Process ID)
    tid = threading.get_ident() # Thread Kimliği
    print(f"[{isim}] Çalışıyor -> PID: {pid} | Thread ID: {tid}")
    time.sleep(1)

if __name__ == "__main__":
    print(f"Ana Program PID: {os.getpid()}\n")

    print("--- 1. MULTITHREADING (İş Parçacıkları) ---")
    print("Dikkat: PID'ler aynı olacak, çünkü aynı işlemcinin içindeler.")
    t1 = threading.Thread(target=is_yap, args=("Thread-1",))
    t2 = threading.Thread(target=is_yap, args=("Thread-2",))
    t1.start(); t2.start()
    t1.join(); t2.join()

    print("\n--- 2. MULTIPROCESSING (Çoklu İşlemci) ---")
    print("Dikkat: PID'ler FARKLI olacak, çünkü farklı çekirdeklerde çalışıyorlar.")
    p1 = Process(target=is_yap, args=("Process-1",))
    p2 = Process(target=is_yap, args=("Process-2",))
    p1.start(); p2.start()
    p1.join(); p2.join()