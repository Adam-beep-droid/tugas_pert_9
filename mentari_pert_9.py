import random

# 1. Membuat list angka acak (20 angka)
angka_acak = [random.randint(1, 100) for _ in range(20)]
print("List angka acak (belum diurutkan):", angka_acak)

# 2. Mengurutkan list menggunakan list.sort()
angka_acak.sort()
print("List angka acak (sudah diurutkan):", angka_acak)
print("-" * 50)


# 3. Implementasi binary_search_iterative
def binary_search_iterative(arr, target):
    """
    Mencari target dalam array terurut secara iteratif.
    Mengembalikan indeks jika ditemukan, -1 jika tidak ditemukan.
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# 4. Implementasi binary_search_recursive
def binary_search_recursive(arr, target, left, right):
    """
    Mencari target dalam array terurut secara rekursif.
    Mengembalikan indeks jika ditemukan, -1 jika tidak ditemukan.
    """
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


# ========== INPUT DARI USER ==========
print("\n=== PROGRAM PENCARIAN BINARY SEARCH ===")
print(f"List angka yang tersedia (sudah diurutkan):")
print(angka_acak)
print(f"Rentang angka dalam list: {angka_acak[0]} s/d {angka_acak[-1]}")

while True:
    try:
        target = int(
            input("\nMasukkan angka yang ingin dicari (atau -1 untuk keluar): ")
        )

        if target == -1:
            print("Terima kasih! Program selesai.")
            break

        print(f"\nMencari angka: {target}")

        # Pencarian iteratif
        hasil_iteratif = binary_search_iterative(angka_acak, target)
        if hasil_iteratif != -1:
            print(f"[Iteratif]   Angka {target} DITEMUKAN pada indeks {hasil_iteratif}")
        else:
            print(f"[Iteratif]   Angka {target} TIDAK DITEMUKAN dalam list")

        # Pencarian rekursif
        hasil_rekursif = binary_search_recursive(
            angka_acak, target, 0, len(angka_acak) - 1
        )
        if hasil_rekursif != -1:
            print(f"[Rekursif]   Angka {target} DITEMUKAN pada indeks {hasil_rekursif}")
        else:
            print(f"[Rekursif]   Angka {target} TIDAK DITEMUKAN dalam list")

    except ValueError:
        print("Error: Masukkan angka yang valid!")
