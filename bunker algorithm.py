# Banker's Algorithm - Deteksi Safe State & Safe Sequence

# Resource tersedia di sistem (A=3, B=3, C=2)
available = [3, 3, 2]

# Maksimal resource yang dibutuhkan tiap proses
max_res = [
    [7, 5, 3],  # P0
    [3, 2, 2],  # P1
    [9, 0, 2],  # P2
    [2, 2, 2],  # P3
    [4, 3, 3],  # P4
]

# Resource yang sudah dipegang tiap proses saat ini
allocation = [
    [0, 1, 0],  # P0
    [2, 0, 0],  # P1
    [3, 0, 2],  # P2
    [2, 1, 1],  # P3
    [0, 0, 2],  # P4
]

n = len(allocation)  # jumlah proses
r = len(available)   # jumlah tipe resource

# Hitung Need = Max - Allocation (sisa kebutuhan tiap proses)
need = [[max_res[i][j] - allocation[i][j]
         for j in range(r)]
         for i in range(n)]

print("Need Matrix:")
for i in range(n):
    print(f"P{i}: {need[i]}")

# work = resource tersedia saat ini
# finish = status proses (sudah selesai atau belum)
# safe_seq = urutan proses yang aman
work = available[:]
finish = [False] * n
safe_seq = []

# Cari safe sequence: proses bisa jalan jika need <= work
while len(safe_seq) < n:
    found = False
    for i in range(n):
        if not finish[i] and all(need[i][j] <= work[j] for j in range(r)):
            print(f"  → P{i} bisa dieksekusi, membebaskan resource")
            # Setelah selesai, kembalikan resource ke work
            work = [work[j] + allocation[i][j] for j in range(r)]
            finish[i] = True
            safe_seq.append(f"P{i}")
            found = True

    # Jika tidak ada proses yang bisa jalan = deadlock
    if not found:
        print("❌ Sistem TIDAK aman! DEADLOCK terdeteksi.")
        break

# Jika semua proses masuk safe_seq = sistem aman
if len(safe_seq) == n:
    print("\n✅ Sistem dalam SAFE STATE!")
    print("Safe Sequence:", " → ".join(safe_seq))