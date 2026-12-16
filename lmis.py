from bisect import bisect_left

def longest_increasing_subsequence(arr):
    if not arr:
        return 0, []

    n = len(arr)
    tails = []
    tails_indices = []
    prev_indices = [-1] * n

    for i, x in enumerate(arr):
        idx = bisect_left(tails, x)

        if idx == len(tails):
            tails.append(x)
            tails_indices.append(i)
        else:
            tails[idx] = x
            tails_indices[idx] = i

        if idx > 0:
            prev_indices[i] = tails_indices[idx - 1]

    lis_sequence = []
    curr = tails_indices[-1]
    while curr != -1:
        lis_sequence.append(arr[curr])
        curr = prev_indices[curr]
    lis_sequence.reverse()

    return len(lis_sequence), lis_sequence

def get_valid_int(prompt="> ", min_val=None):
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Input tidak valid! Angka minimal harus {min_val}.")
                continue
            return value
        except ValueError:
            print("Input tidak valid! Harap masukkan bilangan bulat (integer).")

def header():
    print("Largest Monotonically Increasing Subsequence\n"
          "============================================")
    print("Tugas Praktikum 1 Teori Graf")
    print("Kelompok: 2")
    print("Kelas: C\n")

def example():
    ex = [10, 22, 9, 33, 21, 50, 41, 60, 80]
    length, result = longest_increasing_subsequence(ex)

    print("Contoh perhitungan LMIS")
    print(f"Array awal       : {ex}")
    print(f"Panjang LMIS     : {length}")
    print(f"Subsekuens LMIS  : {result}")
    print()

def main():
    header()
    example()

    print("Input jumlah angka:")
    n = get_valid_int("> ", min_val=0)

    data = []
    if n > 0:
        print(f"\nInput {n} angka:")
        for i in range(n):
            angka = get_valid_int(f"Angka ke-{i+1} > ")
            data.append(angka)

    length, result = longest_increasing_subsequence(data)

    print("\nHasil perhitungan LMIS")
    print(f"Array awal       : {data}")
    print(f"Panjang LMIS     : {length}")
    print(f"Subsekuens LMIS  : {result}")

if __name__ == "__main__":
    main()