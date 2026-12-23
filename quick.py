def partition(arr, low, high):

    pivot = arr[low]

    i = low + 1
    j = high

    while i <= j:

        while i <= high and arr[i] <= pivot:
            i += 1

        while arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]

    return j


def Quick_Sort(arr, low, high):

    if low < high:

        p = partition(arr, low, high)

        Quick_Sort(arr, low, p - 1)
        Quick_Sort(arr, p + 1, high)


arr = list(map(int, input("Enter array elements: ").split()))

print("Original Array:", arr)

Quick_Sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)