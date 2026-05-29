"""
linked_list.py — Single, Double, dan Circular Linked List
Struktur data klasik untuk menyimpan dan mengelola data secara berantai.

Bagian dari: SIAKAD Lite · Capstone Project
PIC       : Anggota 1
"""


# ===========================================================================
#
#   SINGLE LINKED LIST
#
#   Setiap node hanya punya pointer ke node BERIKUTNYA (next).
#   Traversal hanya bisa satu arah: dari head ke tail.
#
#   Visualisasi:
#   HEAD -> [A|next] -> [B|next] -> [C|next] -> None
#
# ===========================================================================

class SLLNode:
    """Satu node dalam Single Linked List."""

    def __init__(self, data):
        """
        Inisialisasi node dengan data dan pointer next = None.

        Args:
            data: Data yang disimpan di node ini (bisa string, int, objek, dll).
        """
        self.data = data    # isi / nilai node
        self.next = None    # pointer ke node berikutnya, awalnya kosong (None)


class SingleLinkedList:
    """
    Single Linked List — rantai node satu arah.

    Digunakan untuk menyimpan koleksi data yang sering ditambah/dihapus
    tanpa perlu tahu ukuran data dari awal (tidak seperti array).

    Attributes:
        head (SLLNode): Node pertama dalam list. None jika list kosong.
    """

    def __init__(self):
        """Inisialisasi list kosong — head belum menunjuk ke mana-mana."""
        self.head = None

    # -------------------------------------------------------------------
    # APPEND — tambah node di paling belakang
    # -------------------------------------------------------------------

    def append(self, data) -> None:
        """
        Menambahkan node baru di akhir list (tail).

        Cara kerja:
        1. Buat node baru.
        2. Jika list kosong, node baru langsung jadi head.
        3. Jika tidak, jalan terus sampai node terakhir, lalu sambungkan.

        Args:
            data: Data yang akan ditambahkan.
        """
        new_node = SLLNode(data)

        # Kasus 1: list masih kosong
        if self.head is None:
            self.head = new_node
            return

        # Kasus 2: list sudah ada isinya — cari node terakhir dulu
        current = self.head
        while current.next is not None:     # terus jalan selama masih ada next
            current = current.next          # pindah ke node berikutnya

        # Sekarang current adalah node terakhir, sambungkan ke node baru
        current.next = new_node

    # -------------------------------------------------------------------
    # DELETE — hapus node berdasarkan data
    # -------------------------------------------------------------------

    def delete(self, data) -> bool:
        """
        Menghapus node pertama yang datanya cocok.

        Cara kerja:
        1. Jika head yang cocok, geser head ke node berikutnya.
        2. Jika bukan head, cari node sebelumnya (prev), lalu bypass node target.

        Args:
            data: Data node yang ingin dihapus.

        Returns:
            bool: True jika berhasil dihapus, False jika tidak ditemukan.
        """
        # List kosong — tidak ada yang bisa dihapus
        if self.head is None:
            return False

        # Kasus: node yang dihapus adalah head
        if self.head.data == data:
            self.head = self.head.next  # head pindah ke node kedua
            return True

        # Kasus: node ada di tengah atau tail
        prev = self.head
        current = self.head.next

        while current is not None:
            if current.data == data:
                prev.next = current.next    # "lompati" node yang dihapus
                return True
            prev = current
            current = current.next

        return False    # data tidak ditemukan

    # -------------------------------------------------------------------
    # SEARCH — cari node berdasarkan data
    # -------------------------------------------------------------------

    def search(self, data) -> bool:
        """
        Mencari apakah data tertentu ada dalam list.

        Args:
            data: Data yang dicari.

        Returns:
            bool: True jika ditemukan, False jika tidak.
        """
        current = self.head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    # -------------------------------------------------------------------
    # DISPLAY — tampilkan semua isi list
    # -------------------------------------------------------------------

    def display(self) -> None:
        """
        Menampilkan semua node dari head ke tail.
        Format: A -> B -> C -> None
        """
        if self.head is None:
            print("  [Single LL kosong]")
            return

        current = self.head
        hasil = []
        while current is not None:
            hasil.append(str(current.data))
            current = current.next

        print("  " + " -> ".join(hasil) + " -> None")


# ===========================================================================
#
#   DOUBLE LINKED LIST
#
#   Setiap node punya DUA pointer: ke node sebelumnya (prev) dan berikutnya (next).
#   Traversal bisa dua arah: maju (forward) maupun mundur (backward).
#
#   Visualisasi:
#   None <- [prev|A|next] <-> [prev|B|next] <-> [prev|C|next] -> None
#
# ===========================================================================

class DLLNode:
    """Satu node dalam Double Linked List."""

    def __init__(self, data):
        """
        Inisialisasi node dengan data, pointer prev, dan pointer next.

        Args:
            data: Data yang disimpan di node ini.
        """
        self.data = data    # isi node
        self.prev = None    # pointer ke node SEBELUMNYA
        self.next = None    # pointer ke node BERIKUTNYA


class DoubleLinkedList:
    """
    Double Linked List — rantai node dua arah.

    Keunggulan dibanding Single LL: bisa traversal dari belakang (tail ke head).
    Berguna jika sering butuh navigasi maju-mundur.

    Attributes:
        head (DLLNode): Node pertama.
        tail (DLLNode): Node terakhir (disimpan agar append O(1)).
    """

    def __init__(self):
        """Inisialisasi list kosong."""
        self.head = None
        self.tail = None    # kita simpan tail agar append lebih cepat

    # -------------------------------------------------------------------
    # APPEND
    # -------------------------------------------------------------------

    def append(self, data) -> None:
        """
        Menambahkan node baru di akhir list.

        Karena kita simpan referensi tail, append langsung O(1)
        tanpa perlu jalan dari head.

        Args:
            data: Data yang akan ditambahkan.
        """
        new_node = DLLNode(data)

        # List masih kosong
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        # Sambungkan node baru ke tail yang lama
        new_node.prev = self.tail       # node baru lihat ke belakang (tail lama)
        self.tail.next = new_node       # tail lama lihat ke depan (node baru)
        self.tail = new_node            # update tail ke node baru

    # -------------------------------------------------------------------
    # DELETE
    # -------------------------------------------------------------------

    def delete(self, data) -> bool:
        """
        Menghapus node pertama yang datanya cocok.

        Di Double LL penghapusan lebih mudah karena tiap node tahu
        siapa prev-nya — tidak perlu lacak dari luar.

        Args:
            data: Data node yang ingin dihapus.

        Returns:
            bool: True jika berhasil, False jika tidak ditemukan.
        """
        current = self.head

        while current is not None:
            if current.data == data:

                # Sambungkan node sebelum dan sesudah current, bypass current
                if current.prev is not None:
                    current.prev.next = current.next    # node sebelum: skip current
                else:
                    self.head = current.next            # current adalah head, geser head

                if current.next is not None:
                    current.next.prev = current.prev    # node sesudah: skip current
                else:
                    self.tail = current.prev            # current adalah tail, geser tail

                return True

            current = current.next

        return False    # tidak ditemukan

    # -------------------------------------------------------------------
    # DISPLAY FORWARD (head -> tail)
    # -------------------------------------------------------------------

    def display(self) -> None:
        """
        Menampilkan list dari head ke tail (maju).
        Format: None <-> A <-> B <-> C <-> None
        """
        if self.head is None:
            print("  [Double LL kosong]")
            return

        current = self.head
        hasil = []
        while current is not None:
            hasil.append(str(current.data))
            current = current.next

        print("  None <-> " + " <-> ".join(hasil) + " <-> None")

    # -------------------------------------------------------------------
    # TRAVERSE BACKWARD (tail -> head)
    # -------------------------------------------------------------------

    def traverse_backward(self) -> None:
        """
        Menampilkan list dari tail ke head (mundur).
        Ini keunggulan Double LL — tidak bisa dilakukan di Single LL.
        Format: None <-> C <-> B <-> A <-> None
        """
        if self.tail is None:
            print("  [Double LL kosong]")
            return

        current = self.tail     # mulai dari belakang!
        hasil = []
        while current is not None:
            hasil.append(str(current.data))
            current = current.prev  # mundur menggunakan pointer prev

        print("  None <-> " + " <-> ".join(hasil) + " <-> None")


# ===========================================================================
#
#   CIRCULAR LINKED LIST
#
#   Mirip Single LL, TAPI node terakhir (tail) tidak menunjuk ke None —
#   melainkan kembali ke HEAD. Membentuk lingkaran (loop) tak berujung.
#
#   Visualisasi:
#   HEAD -> [A|next] -> [B|next] -> [C|next] --+
#     ^                                         |
#     +----------------------------------------+
#
# ===========================================================================

class CLLNode:
    """Satu node dalam Circular Linked List."""

    def __init__(self, data):
        """
        Inisialisasi node.

        Args:
            data: Data yang disimpan di node ini.
        """
        self.data = data
        self.next = None    # akan diarahkan ke head setelah masuk list


class CircularLinkedList:
    """
    Circular Linked List — rantai melingkar tanpa akhir.

    Node terakhir selalu menunjuk kembali ke head, sehingga traversal
    membentuk lingkaran. Berguna untuk penjadwalan round-robin,
    playlist musik (loop), dan skenario giliran berputar.

    Attributes:
        head (CLLNode): Node pertama. None jika list kosong.
    """

    def __init__(self):
        """Inisialisasi list kosong."""
        self.head = None

    # -------------------------------------------------------------------
    # APPEND
    # -------------------------------------------------------------------

    def append(self, data) -> None:
        """
        Menambahkan node baru di akhir list.

        Setelah ditambahkan, pointer next node terakhir diarahkan
        kembali ke head agar sifat circular terjaga.

        Args:
            data: Data yang akan ditambahkan.
        """
        new_node = CLLNode(data)

        # Kasus 1: list masih kosong
        if self.head is None:
            self.head = new_node
            new_node.next = self.head   # tunjuk diri sendiri = circular!
            return

        # Kasus 2: list sudah ada isinya — cari node terakhir
        # Node terakhir adalah node yang next-nya kembali ke head
        current = self.head
        while current.next != self.head:    # berhenti saat sudah satu putaran
            current = current.next

        # Sambungkan: tail lama -> node baru -> head
        current.next = new_node
        new_node.next = self.head   # tutup lingkaran kembali ke head

    # -------------------------------------------------------------------
    # TRAVERSE LOOP (tampilkan satu putaran penuh)
    # -------------------------------------------------------------------

    def traverse_loop(self, steps: int = None) -> None:
        """
        Melakukan traversal melingkar sebanyak `steps` langkah.

        Karena circular, traversal tidak pernah mencapai None —
        kita harus tentukan sendiri kapan berhenti.

        Args:
            steps (int): Jumlah node yang dikunjungi. Default = panjang list (1 putaran).
        """
        if self.head is None:
            print("  [Circular LL kosong]")
            return

        # Hitung panjang list jika steps tidak diberikan
        if steps is None:
            steps = self._length()

        current = self.head
        print(f"  Traversal {steps} langkah:", end=" ")
        for i in range(steps):
            print(current.data, end="")
            if i < steps - 1:
                print(" -> ", end="")
            current = current.next  # terus berputar, tidak pernah None

        print(f" -> (kembali ke '{self.head.data}'...)")

    # -------------------------------------------------------------------
    # DISPLAY (tampilkan semua isi, satu putaran)
    # -------------------------------------------------------------------

    def display(self) -> None:
        """
        Menampilkan semua node dalam satu putaran penuh.
        Format: HEAD: A -> B -> C -> (kembali ke A)
        """
        if self.head is None:
            print("  [Circular LL kosong]")
            return

        current = self.head
        hasil = []
        while True:
            hasil.append(str(current.data))
            current = current.next
            if current == self.head:    # sudah satu putaran penuh, berhenti
                break

        print("  HEAD: " + " -> ".join(hasil) + f" -> (kembali ke '{self.head.data}')")

    # -------------------------------------------------------------------
    # DELETE
    # -------------------------------------------------------------------

    def delete(self, data) -> bool:
        """
        Menghapus node pertama yang datanya cocok.

        Perlu hati-hati menjaga agar lingkaran tetap terbentuk setelah
        penghapusan — tidak boleh ada pointer yang menggantung ke None.

        Args:
            data: Data node yang ingin dihapus.

        Returns:
            bool: True jika berhasil, False jika tidak ditemukan.
        """
        if self.head is None:
            return False

        # Kasus: node yang dihapus adalah head
        if self.head.data == data:
            if self.head.next == self.head:
                # Hanya ada 1 node — hapus semuanya
                self.head = None
            else:
                # Cari tail (node yang next-nya head)
                tail = self.head
                while tail.next != self.head:
                    tail = tail.next
                # Geser head, sambungkan tail ke head baru
                self.head = self.head.next
                tail.next = self.head   # tutup kembali lingkaran
            return True

        # Kasus: node ada di tengah atau tail
        prev = self.head
        current = self.head.next

        while current != self.head:     # berhenti kalau sudah satu putaran
            if current.data == data:
                prev.next = current.next    # bypass node yang dihapus
                return True
            prev = current
            current = current.next

        return False    # tidak ditemukan

    # -------------------------------------------------------------------
    # HELPER — hitung panjang list
    # -------------------------------------------------------------------

    def _length(self) -> int:
        """
        Menghitung jumlah node dalam list.

        Returns:
            int: Jumlah node. 0 jika list kosong.
        """
        if self.head is None:
            return 0

        count = 1
        current = self.head.next
        while current != self.head:
            count += 1
            current = current.next
        return count


# ===========================================================================
# DEMO ISOLATED — python structures/linked_list.py
# ===========================================================================

if __name__ == "__main__":

    # -----------------------------------------------------------------------
    # DEMO SINGLE LINKED LIST
    # -----------------------------------------------------------------------
    print("=" * 55)
    print("  DEMO SINGLE LINKED LIST")
    print("=" * 55)

    sll = SingleLinkedList()

    print("\n[1] Append: Andi, Budi, Citra, Dian")
    sll.append("Andi")
    sll.append("Budi")
    sll.append("Citra")
    sll.append("Dian")
    sll.display()

    print("\n[2] Search 'Citra'  :", sll.search("Citra"))
    print("    Search 'Zara'   :", sll.search("Zara"))

    print("\n[3] Delete 'Budi' (tengah)")
    sll.delete("Budi")
    sll.display()

    print("\n[4] Delete 'Andi' (head)")
    sll.delete("Andi")
    sll.display()

    print("\n[5] Delete 'Dian' (tail)")
    sll.delete("Dian")
    sll.display()

    print("\n[6] Delete dari list kosong:")
    sll.delete("Siapapun")
    sll.display()

    # -----------------------------------------------------------------------
    # DEMO DOUBLE LINKED LIST
    # -----------------------------------------------------------------------
    print("\n" + "=" * 55)
    print("  DEMO DOUBLE LINKED LIST")
    print("=" * 55)

    dll = DoubleLinkedList()

    print("\n[1] Append: X, Y, Z")
    dll.append("X")
    dll.append("Y")
    dll.append("Z")

    print("    Maju  (head->tail) :", end=" ")
    dll.display()
    print("    Mundur(tail->head) :", end=" ")
    dll.traverse_backward()

    print("\n[2] Delete 'Y' (tengah)")
    dll.delete("Y")
    print("    Maju  :", end=" ")
    dll.display()
    print("    Mundur:", end=" ")
    dll.traverse_backward()

    print("\n[3] Delete 'X' (head)")
    dll.delete("X")
    print("    Maju  :", end=" ")
    dll.display()
    print("    Mundur:", end=" ")
    dll.traverse_backward()

    # -----------------------------------------------------------------------
    # DEMO CIRCULAR LINKED LIST
    # -----------------------------------------------------------------------
    print("\n" + "=" * 55)
    print("  DEMO CIRCULAR LINKED LIST")
    print("=" * 55)

    cll = CircularLinkedList()

    print("\n[1] Append: Senin, Selasa, Rabu, Kamis")
    cll.append("Senin")
    cll.append("Selasa")
    cll.append("Rabu")
    cll.append("Kamis")
    cll.display()

    print("\n[2] Traverse satu putaran (4 langkah):")
    cll.traverse_loop()

    print("\n[3] Traverse lebih dari satu putaran (7 langkah — buktikan melingkar):")
    cll.traverse_loop(steps=7)

    print("\n[4] Delete 'Selasa'")
    cll.delete("Selasa")
    cll.display()

    print("\n[5] Delete 'Senin' (head)")
    cll.delete("Senin")
    cll.display()

    print("\nDemo selesai.")
