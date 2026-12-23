def partition(arr, low, high):

    pivot = arr[low]

    i = low + 1
    j = high

    global swap
    global total_swaps

    while i <= j:

        # Check for elements smaller than pivot
        while i <= high and arr[i] <= pivot:
            i += 1

        # Check for elements larger than pivot
        while j >= low and arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
            total_swaps += 1

    # replace pivot
    arr[low], arr[j] = arr[j], arr[low]
    total_swaps += 1

    return j


def quick_sort(arr, low, high):

    global total_partitions

    if low < high:

        total_partitions += 1

        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


arr = list(map(int, input("Enter array elements: ").split()))

total_swaps = 0
total_partitions = 0

print("Original Array:", arr)

quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)
print("Total Partitions:", total_partitions)
print("Total Swaps:", total_swaps)