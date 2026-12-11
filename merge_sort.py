import time
# Operation counters
comparison_count = 0
swap_count = 0

def merge_sort(arr):
    global swap_count, comparison_count
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)

        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            comparison_count += 1
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            swap_count += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1
            swap_count += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1
            swap_count += 1

# Sample array
arr = [5,1,9,2,7,3,8]

# Measure execution time
start_time = time.perf_counter()
merge_sort(arr)
end_time = time.perf_counter()

# Display the sorted output
print("Merge Sort:", arr)
print("Comparisons:", comparison_count)
print("Swaps:", swap_count)
print(f"Time: {end_time - start_time:.5f} seconds")
