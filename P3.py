import random
import time

def insertion_sort_stats(arr):
    comparisons = 0
    shifts = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
    return comparisons, shifts

for n in [100, 1000, 3000]:
    data = [random.randint(1, 10000) for _ in range(n)]
    start = time.perf_counter()
    comps, shfts = insertion_sort_stats(data.copy())
    elapsed = (time.perf_counter() - start) * 1000
    print(f"n={n} | Time: {elapsed:.2f} ms | Comparisons: {comps} | Shifts: {shfts}")
