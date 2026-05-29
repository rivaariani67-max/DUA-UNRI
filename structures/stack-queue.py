"""
stack_queue.py — Stack dan Queue
Dua struktur data klasik berbasis node untuk manajemen urutan data.

Bagian dari: SIAKAD Lite · Capstone Project
PIC       : Anggota 1
"""


# ===========================================================================
#
#   STACK
#
#   Struktur data LIFO — Last In First Out.
#   Node terakhir yang masuk adalah yang pertama keluar.
#
#   Visualisasi:
#   TOP -> [C|next] -> [B|next] -> [A|next] -> None
#          (masuk terakhir)               (masuk pertama)
#
# ===========================================================================

class StackNode:
    """Satu node dalam Stack."""

    def __init__(self, data):
        """
        Inisialisasi node dengan data dan pointer next.

        Args:
            data: Data yang disimpan di node ini.
        """
        self.data = data    # isi node
        self.next = None    # pointer ke node di bawahnya


class Stack:
    """
    Stack — tumpukan data dengan prinsip LIFO (Last In First Out).

    Digunakan untuk Activity Log di SIAKAD: aksi terbaru tampil paling atas.
    Seperti tumpukan buku — yang terakhir ditaruh, pertama diambil.

    Time Complexity:
        push()  : O(1) — tambah di atas
        pop()   : O(1) — ambil dari atas
        peek()  : O(1) — lihat atas tanpa hapus

    Attributes:
        top (StackNode): Node paling atas tumpukan. None jika kosong.
        _size (int)    : Jumlah elemen saat ini.
    """

    def __init__(self):
        """Inisialisasi stack kosong."""
        self.top = None     # node paling atas, awalnya kosong
        self._size = 0      # counter jumlah elemen

    # -------------------------------------------------------------------
    # PUSH — masukkan data ke atas tumpukan
    # -------------------------------------------------------------------

    def push(self, data) -> None:
        """
        Menambahkan data baru di atas tumpukan (top).

        Cara kerja:
        1. Buat node baru.
        2. Node baru menunjuk ke top yang lama.
        3. top sekarang adalah node baru.

        Args:
            data: Data yang akan di-push.
        """
        new_node = StackNode(data)
        new_node.next = self.top    # node baru menunjuk ke top lama
        self.top = new_node         # top sekarang adalah node baru
        self._size += 1

    # -------------------------------------------------------------------
    # POP — ambil dan hapus data dari atas tumpukan
    # -------------------------------------------------------------------

    def pop(self):
        """
        Mengambil dan menghapus data dari atas tumpukan.

        Returns:
            Data dari top, atau None jika stack kosong.
        """
        if self.is_empty():
            print("  [Stack kosong, tidak ada yang di-pop]")
            return None

        data = self.top.data        # simpan data yang akan dikembalikan
        self.top = self.top.next    # geser top ke node di bawahnya
        self._size -= 1
        return data

    # -------------------------------------------------------------------
    # PEEK — lihat data paling atas tanpa menghapus
    # -------------------------------------------------------------------

    def peek(self):
        """
        Melihat data paling atas tanpa menghapusnya.

        Returns:
            Data dari top, atau None jika stack kosong.
        """
        if self.is_empty():
            return None
        return self.top.data

    # -------------------------------------------------------------------
    # IS_EMPTY — cek apakah stack kosong
    # -------------------------------------------------------------------

    def is_empty(self) -> bool:
        """
        Mengecek apakah stack tidak punya elemen.

        Returns:
            bool: True jika kosong, False jika ada isinya.
        """
        return self.top is None

    # -------------------------------------------------------------------
    # DISPLAY — tampilkan isi stack dari atas ke bawah
    # -------------------------------------------------------------------

    def display(self) -> None:
        """
        Menampilkan semua elemen dari top ke bawah.
        Format: TOP -> C -> B -> A -> None
        """
        if self.is_empty():
            print("  [Stack kosong]")
            return

        current = self.top
        hasil = []
        while current is not None:
            hasil.append(str(current.data))
            current = current.next

        print("  TOP -> " + " -> ".join(hasil) + " -> None")
        print(f"  Total elemen: {self._size}")


# ===========================================================================
#
#   QUEUE
#
#   Struktur data FIFO — First In First Out.
#   Node pertama yang masuk adalah yang pertama keluar.
#
#   Visualisasi:
#   FRONT -> [A|next] -> [B|next] -> [C|next] -> None
#            (masuk pertama,                  (masuk terakhir,
#             keluar pertama)                  keluar terakhir)
#                                              <- REAR
#
# ===========================================================================

class QueueNode:
    """Satu node dalam Queue."""

    def __init__(self, data):
        """
        Inisialisasi node dengan data dan pointer next.

        Args:
            data: Data yang disimpan di node ini.
        """
        self.data = data    # isi node
        self.next = None    # pointer ke node berikutnya di antrian


class Queue:
    """
    Queue — antrian data dengan prinsip FIFO (First In First Out).

    Digunakan untuk antrian KRS di SIAKAD: mahasiswa yang daftar duluan
    diproses duluan. Seperti antrian kasir — masuk dari belakang, keluar dari depan.

    Kita simpan pointer ke front DAN rear agar enqueue O(1)
    tanpa perlu jalan dari awal setiap kali tambah elemen.

    Time Complexity:
        enqueue() : O(1) — tambah di belakang (rear)
        dequeue() : O(1) — ambil dari depan (front)
        peek()    : O(1) — lihat depan tanpa hapus

    Attributes:
        front (QueueNode): Node paling depan antrian.
        rear  (QueueNode): Node paling belakang antrian.
        _size (int)      : Jumlah elemen saat ini.
    """

    def __init__(self):
        """Inisialisasi queue kosong."""
        self.front = None   # node paling depan (yang akan keluar duluan)
        self.rear = None    # node paling belakang (tempat masuk baru)
        self._size = 0      # counter jumlah elemen

    # -------------------------------------------------------------------
    # ENQUEUE — masukkan data ke belakang antrian
    # -------------------------------------------------------------------

    def enqueue(self, data) -> None:
        """
        Menambahkan data baru di belakang antrian (rear).

        Cara kerja:
        1. Buat node baru.
        2. Jika antrian kosong, node baru jadi front sekaligus rear.
        3. Jika tidak, sambungkan ke rear yang lama, lalu update rear.

        Args:
            data: Data yang akan di-enqueue.
        """
        new_node = QueueNode(data)

        # Antrian kosong — node baru jadi satu-satunya elemen
        if self.rear is None:
            self.front = new_node
            self.rear = new_node
            self._size += 1
            return

        # Sambungkan node baru ke belakang antrian
        self.rear.next = new_node   # rear lama menunjuk ke node baru
        self.rear = new_node        # update rear ke node baru
        self._size += 1

    # -------------------------------------------------------------------
    # DEQUEUE — ambil dan hapus data dari depan antrian
    # -------------------------------------------------------------------

    def dequeue(self):
        """
        Mengambil dan menghapus data dari depan antrian (front).

        Returns:
            Data dari front, atau None jika queue kosong.
        """
        if self.is_empty():
            print("  [Queue kosong, tidak ada yang di-dequeue]")
            return None

        data = self.front.data          # simpan data yang akan dikembalikan
        self.front = self.front.next    # geser front ke node berikutnya

        # Jika setelah dequeue antrian jadi kosong, reset rear juga
        if self.front is None:
            self.rear = None

        self._size -= 1
        return data

    # -------------------------------------------------------------------
    # PEEK — lihat data paling depan tanpa menghapus
    # -------------------------------------------------------------------

    def peek(self):
        """
        Melihat data paling depan antrian tanpa menghapusnya.

        Returns:
            Data dari front, atau None jika queue kosong.
        """
        if self.is_empty():
            return None
        return self.front.data

    # -------------------------------------------------------------------
    # IS_EMPTY — cek apakah queue kosong
    # -------------------------------------------------------------------

    def is_empty(self) -> bool:
        """
        Mengecek apakah queue tidak punya elemen.

        Returns:
            bool: True jika kosong, False jika ada isinya.
        """
        return self.front is None

    # -------------------------------------------------------------------
    # DISPLAY — tampilkan isi queue dari depan ke belakang
    # -------------------------------------------------------------------

    def display(self) -> None:
        """
        Menampilkan semua elemen dari front ke rear.
        Format: FRONT -> A -> B -> C -> None [REAR: C]
        """
        if self.is_empty():
            print("  [Queue kosong]")
            return

        current = self.front
        hasil = []
        while current is not None:
            hasil.append(str(current.data))
            current = current.next

        print("  FRONT -> " + " -> ".join(hasil) + " -> None")
        print(f"  REAR: '{self.rear.data}' | Total elemen: {self._size}")


# ===========================================================================
# DEMO ISOLATED — python structures/stack_queue.py
# ===========================================================================

if __name__ == "__main__":

    # -----------------------------------------------------------------------
    # DEMO STACK — Activity Log (LIFO)
    # -----------------------------------------------------------------------
    print("=" * 55)
    print("  DEMO STACK — Activity Log (LIFO)")
    print("=" * 55)

    stack = Stack()

    print("\n[1] Push 3 aksi ke log:")
    stack.push("Login: Andi")
    stack.push("Tambah MK: Algoritma")
    stack.push("Submit KRS")
    stack.display()

    print(f"\n[2] Peek (aksi terbaru): '{stack.peek()}'")

    print("\n[3] Pop — ambil aksi terbaru:")
    aksi = stack.pop()
    print(f"    Aksi di-pop: '{aksi}'")
    stack.display()

    print("\n[4] Push aksi baru:")
    stack.push("Edit Profil")
    stack.display()

    print("\n[5] Pop semua sampai kosong:")
    while not stack.is_empty():
        print(f"    Pop: '{stack.pop()}'")
    stack.display()

    print("\n[6] Pop dari stack kosong:")
    stack.pop()

    # -----------------------------------------------------------------------
    # DEMO QUEUE — Antrian KRS (FIFO)
    # -----------------------------------------------------------------------
    print("\n" + "=" * 55)
    print("  DEMO QUEUE — Antrian KRS (FIFO)")
    print("=" * 55)

    queue = Queue()

    print("\n[1] Enqueue 4 mahasiswa ke antrian KRS:")
    queue.enqueue("2110101001 - Andi")
    queue.enqueue("2110101002 - Budi")
    queue.enqueue("2110101003 - Citra")
    queue.enqueue("2110101004 - Dian")
    queue.display()

    print(f"\n[2] Peek (giliran pertama): '{queue.peek()}'")

    print("\n[3] Dequeue — proses mahasiswa pertama:")
    mahasiswa = queue.dequeue()
    print(f"    Diproses: '{mahasiswa}'")
    queue.display()

    print("\n[4] Enqueue mahasiswa baru (daftar belakangan):")
    queue.enqueue("2110101005 - Eka")
    queue.display()

    print("\n[5] Proses semua antrian sampai habis:")
    while not queue.is_empty():
        print(f"    Proses: '{queue.dequeue()}'")
    queue.display()

    print("\n[6] Dequeue dari queue kosong:")
    queue.dequeue()

    print("\nDemo selesai.")
