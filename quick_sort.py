import time

# Operation counters
comparison_count = 0
swap_count = 0

def quick_sort(arr, low, high):
    global comparison_count, swap_count
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    global comparison_count, swap_count
    pivot = arr[high]  # Select the last element as the pivot
    i = low - 1  # Index of the smaller element

    for j in range(low, high):
        comparison_count += 1
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            swap_count += 1

    # Move the pivot to its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    swap_count += 1
    return i + 1

# Sample array
arr = [5, 1, 9, 2, 7, 3, 8]

# Measure execution time
start_time = time.perf_counter()
quick_sort(arr, 0, len(arr) - 1)
end_time = time.perf_counter()

# نمایش خروجی مرتب و مرتب با Operation counters
print("Quick Sort:", arr)
print("Comparisons:", comparison_count)
print("Swaps:", swap_count)
print(f"Time: {end_time - start_time:.5f} seconds")







